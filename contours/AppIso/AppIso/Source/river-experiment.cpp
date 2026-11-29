#include "main-window.h"
#include "river-generation.h"
#include "iso-line-terrain.h"
#include "field-export.h"
#include "bank-adaptation.h"

void get_pixel_sizes_for_box(const Box2&, int, int, int&, int&);

#include <QtCore/QDir>
#include <QtCore/QElapsedTimer>
#include <QtCore/QFile>
#include <QtCore/QFileInfo>
#include <QtCore/QSaveFile>
#include <QtCore/QTextStream>
#include <QtGui/QImageReader>
#include <QtSvg/QSvgRenderer>

#include <cmath>
#include <limits>

namespace
{
	struct RiverPoint
	{
		Vector2 p;
		double elevation;
	};

	struct RiverNode
	{
		int node;
		double elevation; // requested elevation, interpolated along the polyline
	};

	// Reads "x,y,elevation" lines (meters), from the mouth to the source.
	// Empty lines, lines starting with '#' and non-numeric lines (header) are skipped.
	QVector<RiverPoint> ReadRiverCsv(const QString& file)
	{
		QVector<RiverPoint> river;
		QFile f(file);
		if (!f.open(QIODevice::ReadOnly | QIODevice::Text))
			return river;

		QTextStream in(&f);
		while (!in.atEnd())
		{
			QString line = in.readLine().trimmed();
			if (line.isEmpty() || line.startsWith('#'))
				continue;
			QStringList cols = line.split(',');
			if (line == "x,y,elevation") continue;
			if (cols.size() != 3) { qCritical()<<"Invalid river CSV row"<<line; return {}; }
			bool okx, oky, oke;
			double x = cols[0].toDouble(&okx), y = cols[1].toDouble(&oky), e = cols[2].toDouble(&oke);
			if (!(okx && oky && oke) || !std::isfinite(x) || !std::isfinite(y) || !std::isfinite(e)
				|| e<0 || e>1 || std::fabs(x)>500 || std::fabs(y)>500)
			{ qCritical()<<"Nonfinite or out-of-domain river row"<<line; return {}; }
			river.append({ Vector2(x, y), e });
		}
		return river;
	}

	// Decision D2: a river must not go up from mouth to source. Running maximum; returns the number of corrected points.
	int MakeMonotonic(QVector<RiverPoint>& river)
	{
		int corrected = 0;
		for (int k = 1; k < river.size(); ++k)
		{
			if (river[k].elevation < river[k - 1].elevation)
			{
				river[k].elevation = river[k - 1].elevation;
				++corrected;
			}
		}
		return corrected;
	}

	int NearestNode(const GraphPoisson& g, const Vector2& q)
	{
		int best = -1;
		double bestDist = Math::Infinity;
		for (int i = 0; i < g.Size(); ++i)
		{
			double d = SquaredNorm(g.Position(i) - q);
			if (d < bestDist)
			{
				bestDist = d;
				best = i;
			}
		}
		return best;
	}

	// Decision D4: walk the polyline with a step of r/4 and keep the nearest graph node at each step, without repetition.
	QVector<RiverNode> MapRiverToGraph(const GraphPoisson& g, const QVector<RiverPoint>& river, double& maxSnap)
	{
		QVector<RiverNode> nodes;
		QSet<int> used;
		auto add = [&](const Vector2& q, double e) {
			int n = NearestNode(g, q);
			if (n != -1) maxSnap=std::max(maxSnap,Norm(g.Position(n)-q));
			if (n != -1 && !used.contains(n))
			{
				used.insert(n);
				nodes.append({ n, e });
			}
		};

		if (river.size() == 1)
			add(river[0].p, river[0].elevation);

		double step = g.Radius() / 4;
		for (int k = 0; k + 1 < river.size(); ++k)
		{
			Vector2 a = river[k].p, b = river[k + 1].p;
			int n = Math::Max(1, int(std::ceil(Norm(b - a) / step)));
			for (int s = 0; s <= n; ++s)
			{
				double t = double(s) / n;
				add(a + t * (b - a), river[k].elevation + t * (river[k + 1].elevation - river[k].elevation));
			}
		}
		return nodes;
	}

	// Number of consecutive river nodes that are not neighbours in the graph (a gap breaks the no-pit argument)
	int CountGaps(const GraphPoisson& g, const QVector<RiverNode>& nodes)
	{
		int gaps = 0;
		for (int k = 0; k + 1 < nodes.size(); ++k)
		{
			if (!g.Neighbours(nodes[k].node).contains(nodes[k + 1].node))
				++gaps;
		}
		return gaps;
	}
}

/*
 * River experiment, same setup as GenerateFigure11 (mask, histogram, ~3000 particles).
 *
 * \param mode "baseline": river drawn in the probability map P (Figure 11), no seeds;
 *             "control": uniform P, no seeds (isolates the effect of the river);
 *             "reserve" / "passive": uniform P and the river of riverFile as seeds (decision D1 A / B);
 *             "channel": as "reserve", but the growth does not spread from the river (incised riverbed)
 * \param riverFile CSV "x,y,elevation" from mouth to source. For the baseline it is only used to measure.
 * \param seed Seed of the random generators (239 = default of the original code)
 * \param prefix Output folder
 * \param spreadDelayLevels "channel" only: delay before a river node spreads the growth, in height levels
 *        (one level = number of nodes / number of histogram bins ranks); negative = never
 */
bool MainWindow::RunRiverExperiment(const QString& mode, const QString& riverFile, int seed, const QString& prefix,
	double spreadDelayLevels, const QString& probabilityFile, bool repairProfile, double bankWidth,
	const QVector<SeedBand>& bands)
{
	const bool useBand = !bands.isEmpty();
	const SeedBand first = useBand ? bands[0] : SeedBand{};
	QStringList bandSpecs;
	for (const SeedBand& b : bands)
	{
		QString s = QString("%1,%2,%3,%4").arg(b.inner).arg(b.outer).arg(b.offset).arg(b.spacing);
		if (b.coastClearance > 0 || b.corridorHalfWidth > 0)
			s += QString(",%1,%2").arg(b.coastClearance).arg(b.coastOffset);
		if (b.corridorHalfWidth > 0)
			s += QString(",%1").arg(b.corridorHalfWidth);
		bandSpecs << s;
	}
	if (useBand && mode != "channel")
	{
		qCritical() << "[River] --seed-band is only available with --experiment channel";
		return false;
	}
	if (!QDir().mkpath(prefix))
	{
		qCritical() << "[River] Cannot create output directory" << prefix;
		return false;
	}
	// Mark every attempt before reading inputs. A failed rerun must not leave old
	// artifacts looking like evidence for the new attempt.
	auto writeStatus = [&](const QByteArray& status) {
		QSaveFile file(prefix + "run_status.txt");
		if (!file.open(QIODevice::WriteOnly) || file.write(status) != status.size() || !file.commit())
		{
			qCritical() << "[River] Cannot record run status in" << prefix;
			return false;
		}
		return true;
	};
	if (!writeStatus("running\n"))
		return false;
	// Remove only our expected visual files, never directories. This prevents a
	// silent exporter failure from passing validation with a previous image.
	for (const QString& name : {QString("isos.svg"), QString("terrain.png"), QString("proba.png")})
	{
		QString path = prefix + name;
		if (QFileInfo::exists(path) && (!QFileInfo(path).isFile() || !QFile::remove(path)))
		{
			writeStatus("invalid\n");
			qCritical() << "[River] Cannot replace visual artifact" << path;
			return false;
		}
	}

	IsoVectoGenerationRiver::Mode genMode;
	const bool riverInP = (mode == "baseline");
	if (!probabilityFile.isEmpty() && QImage(probabilityFile).isNull())
	{ qCritical()<<"[River] Invalid probability image"<<probabilityFile; return false; }
	if (mode == "baseline" || mode == "control")
		genMode = IsoVectoGenerationRiver::Mode::None;
	else if (mode == "reserve")
		genMode = IsoVectoGenerationRiver::Mode::Reserve;
	else if (mode == "passive")
		genMode = IsoVectoGenerationRiver::Mode::Passive;
	else if (mode == "channel")
		genMode = IsoVectoGenerationRiver::Mode::Channel;
	else
	{
		qCritical() << "[River] Unknown mode" << mode << "(baseline, control, reserve, passive, channel)";
		return false;
	}

	QVector<RiverPoint> river;
	if (!riverFile.isEmpty())
	{
		river = ReadRiverCsv(riverFile);
		if (river.size()<2)
		{
			qCritical() << "[River] No point read from" << riverFile;
			return false;
		}
	}
	else if (genMode != IsoVectoGenerationRiver::Mode::None)
	{
		qCritical() << "[River] Mode" << mode << "needs --river <file.csv>";
		return false;
	}
	int corrected=0;
	if (repairProfile)
	{
		corrected=MakeMonotonic(river);
		if (corrected) qWarning()<<"[River] Explicit profile repair raised points:"<<corrected;
	}
	else for(int k=1;k<river.size();++k)
		if (river[k].elevation<river[k-1].elevation)
		{ qCritical()<<"[River] Nonmonotonic profile; use --repair-profile to request the legacy correction"; return false; }

	// Same inputs and call order as GenerateFigure11, so that "baseline" with seed 239 reproduces it
	Random::R239 = Random(seed);
	ChangeBoxes(Box2(500));
	ChangeMaskFromFile("../Images/input/mask.png");
	ChangeHistogramFromFile("../Data/dems/rockies_zoom_breach.png", 12);
	ChangeEstimatedNbParticles(3000);
	if (riverInP)
		ChangeNoiseFromFile(probabilityFile.isEmpty()?"../Images/input/proba.png":probabilityFile, 4);
	else
		ChangeNoise(ScalarField2(Box2(0.5), 256, 256, 1));

	QElapsedTimer timer;
	timer.start();
	CreateGenerationZones();
	qint64 msGraph = timer.elapsed();
	const GraphPoisson& g = m_generation_graph_zones;
	const int n = g.Size();

	// River nodes and target ranks (start of the histogram bin nearest to the requested elevation)
	double maxSnap=0;
	QVector<RiverNode> riverNodes = MapRiverToGraph(g, river,maxSnap);
	int gaps = CountGaps(g, riverNodes);
	if (!river.isEmpty() && (riverNodes.size()<2 || gaps || maxSnap>3*g.Radius()))
	{ qCritical()<<"[River] Inadmissible projection: gaps"<<gaps<<"max distance"<<maxSnap; return false; }

	Histogram h = m_generation_histogram.ToHistogram(n);
	QVector<int> binStart;
	int count = 0;
	for (int i = 0; i < h.GetSize(); ++i)
	{
		binStart.append(count);
		count += h.Value(i);
	}
	auto nearestBin = [&](double e) {
		int best = -1;
		double bestDist = Math::Infinity;
		for (int i = 0; i < h.GetSize(); ++i)
		{
			double d = std::fabs(m_generation_histogram.GetKey(i) - e);
			if (h.Value(i) > 0 && d < bestDist)
			{
				bestDist = d;
				best = i;
			}
		}
		return best;
	};

	QVector<IsoVectoGenerationRiver::Seed> seeds;
	for (const RiverNode& rn : riverNodes)
		seeds.append({ rn.node, binStart[nearestBin(rn.elevation)] });

	// Bank band (experiment 2): nodes off the coast and off the riverbed whose distance to the drawn
	// polyline is in [bandInner, bandOuter). Target: histogram bin of the nearest point of the polyline
	// plus bandOffsetBins. Reserved like the riverbed, but they join the growth front as soon as they
	// are activated, so the surrounding terrain grows from them.
	// Experiment 3: with bandSpacing > 0, transverse corridors (nodes closer than bandInner to the polyline
	// whose arc-length position is within one Poisson radius of a multiple of bandSpacing) link the band to
	// the riverbed. A breadth-first search from the riverbed through corridor and band nodes gives every
	// seeded node a target strictly greater than the one of the node that reached it, so each seed has a
	// lower neighbour when activated (no pits). Unreached candidates are not seeded.
	QHash<int, int> seedKind; // 1 = band, 2 = corridor
	int bandUnreached = 0, bandMaxShift = 0;
	if (useBand)
	{
		QSet<int> riverIds;
		for (const RiverNode& rn : riverNodes)
			riverIds.insert(rn.node);
		QVector<double> cumul(river.size(), 0.0);
		for (int k = 1; k < river.size(); ++k)
			cumul[k] = cumul[k - 1] + Norm(river[k].p - river[k - 1].p);

		QVector<int> desired(n, -1);   // desired target rank of a candidate, -1 if not a candidate
		QVector<int> kind(n, 0);
		QVector<int> coastNodes;       // only used by bands with a coast clearance (experiment 9)
		for (int i = 0; i < n; ++i)
			if (g.IsBorder(i))
				coastNodes.append(i);
		for (int i = 0; i < n; ++i)
		{
			if (g.IsBorder(i) || riverIds.contains(i))
				continue;
			Vector2 p = g.Position(i);
			double best = Math::Infinity, elevation = 0, arc = 0;
			for (int k = 0; k + 1 < river.size(); ++k)
			{
				Vector2 a = river[k].p, b = river[k + 1].p, ab = b - a;
				double len2 = SquaredNorm(ab);
				double t = len2 > 0 ? Math::Clamp(((p - a) * ab) / len2, 0.0, 1.0) : 0.0;
				double d = Norm(p - (a + t * ab));
				if (d < best)
				{
					best = d;
					elevation = river[k].elevation + t * (river[k + 1].elevation - river[k].elevation);
					arc = cumul[k] + t * std::sqrt(len2);
				}
			}
			const int bedBin = nearestBin(elevation);
			// Experiment 7: several bands. A corridor wins over a band (it cuts through an inner band, like a
			// tributary crossing a bank); where corridors of different bands overlap, the lowest desired
			// target wins. With a single band, corridors (< inner) and band ([inner, outer)) never overlap,
			// so this is exactly the single-band rule of experiments 2, 3 and 5.
			int corridorTarget = -1;
			for (const SeedBand& b : bands)
			{
				if (b.spacing <= 0 || best >= b.inner)
					continue;
				double m = std::fmod(arc, b.spacing);
				const double halfWidth = b.corridorHalfWidth > 0 ? b.corridorHalfWidth : g.Radius();
				if (std::min(m, b.spacing - m) <= halfWidth)
				{
					int extra = b.inner > 0 ? int(std::floor(b.offset * best / b.inner)) : 0;
					int t = binStart[std::min(bedBin + extra, h.GetSize() - 1)];
					corridorTarget = corridorTarget < 0 ? t : std::min(corridorTarget, t);
				}
			}
			if (corridorTarget >= 0)
			{
				desired[i] = corridorTarget;
				kind[i] = 2;
				continue;
			}
			for (const SeedBand& b : bands)
			{
				if (best >= b.inner && best < b.outer)
				{
					// Experiment 9: near the coast the band can be raised (a dam at the mouth end)
					int offset = b.offset;
					if (b.coastClearance > 0)
					{
						double dCoast = Math::Infinity;
						for (int c : coastNodes)
							dCoast = std::min(dCoast, Norm(p - g.Position(c)));
						if (dCoast < b.coastClearance)
							offset = b.coastOffset;
					}
					desired[i] = binStart[std::min(bedBin + offset, h.GetSize() - 1)];
					kind[i] = 1;
					break;
				}
			}
		}

		bool anyCorridor = false;
		for (const SeedBand& b : bands)
			anyCorridor = anyCorridor || b.spacing > 0;
		QVector<int> target(n, -1);
		if (!anyCorridor)
		{
			// Experiment 2: band only, each node at its desired target (may create pits)
			for (int i = 0; i < n; ++i)
				if (kind[i] == 1)
					target[i] = desired[i];
		}
		else
		{
			QVector<int> queue;
			QVector<int> reached(n, -1); // target used as parent value; bed nodes hold their own target
			for (const RiverNode& rn : riverNodes)
			{
				reached[rn.node] = binStart[nearestBin(rn.elevation)];
				queue.append(rn.node);
			}
			for (int q = 0; q < queue.size(); ++q)
			{
				int u = queue[q];
				for (int v : g.Neighbours(u))
				{
					if (kind[v] == 0 || reached[v] != -1)
						continue;
					int t = std::max(desired[v], reached[u] + 1);
					bandMaxShift = std::max(bandMaxShift, t - desired[v]);
					reached[v] = t;
					target[v] = t;
					queue.append(v);
				}
			}
		}
		for (int i = 0; i < n; ++i)
		{
			if (kind[i] == 0)
				continue;
			if (target[i] < 0)
			{
				++bandUnreached;
				continue;
			}
			seeds.append({ i, target[i], true });
			seedKind[i] = kind[i];
		}
	}
	int bandNodeCount = 0, corridorNodeCount = 0;
	for (int k : seedKind)
		(k == 1 ? bandNodeCount : corridorNodeCount)++;

	// Growth
	timer.restart();
	IsoVectoGenerationRiver gen(g, m_generation_noise, genMode, seeds, seed);
	double delayCount=spreadDelayLevels*n/h.GetSize();
	if (!std::isfinite(delayCount) || delayCount>std::numeric_limits<int>::max()) return false;
	const int spreadDelayRanks = spreadDelayLevels < 0 ? -1 : int(std::lround(delayCount));
	gen.SetSpreadDelay(spreadDelayRanks);
	if (!gen.Generate())
	{
		writeStatus("invalid\n");
		qCritical() << "[River] Invalid or incomplete growth; height conversion and export cancelled";
		return false;
	}
	qint64 msGrowth = timer.elapsed();
	IsoVectoGenerationRiver::Stats stats = gen.GetStats();

	m_generation_graph_result = gen.Result();
	m_generation_graph_proba = gen.Proba();
	timer.restart();
	QVector<double> originalHeights;
	BankResult bankResult;
	qint64 msBank=0;
	if(bankWidth==0)
		SetIsosFromHistogram();
	else
	{
		m_generation_graph_heights=m_generation_graph_result;
		m_generation_graph_heights.SetValueFromHistogram(m_generation_histogram);
		std::vector<BankPoint> points;std::vector<int> course;
		QSet<int> riverIds;for(const auto& rn:riverNodes){riverIds.insert(rn.node);course.push_back(rn.node);}
		for(int i=0;i<n;++i)
		{
			Vector2 p=g.Position(i);originalHeights.append(m_generation_graph_heights[i]);
			points.push_back({p[0],p[1],m_generation_graph_heights[i],g.IsBorder(i)||riverIds.contains(i)});
		}
		QElapsedTimer bankTimer;bankTimer.start();
		bankResult=AdaptBanks(points,course,bankWidth);msBank=bankTimer.elapsed();
		if(!bankResult.valid)
		{
			writeStatus("incompatible\n");
			qCritical()<<"BANK_ADAPTATION_REJECTED ambiguous"<<bankResult.ambiguous;
			return false;
		}
		for(int i=0;i<n;++i) m_generation_graph_heights[i]=bankResult.heights[i];
		// Preserve nonascending reachability to some modeled coastline on the graph.
		QVector<bool> reached(n,false);QVector<int> queue;
		for(int i=0;i<n;++i) if(g.IsBorder(i)){reached[i]=true;queue.append(i);}
		for(int k=0;k<queue.size();++k) for(int v:g.Neighbours(queue[k]))
			if(!reached[v] && m_generation_graph_heights[v]+1e-9>=m_generation_graph_heights[queue[k]])
			{reached[v]=true;queue.append(v);}
		if(queue.size()!=n)
		{
			writeStatus("incompatible\n");
			qCritical()<<"BANK_ADAPTATION_REJECTED unreachable nodes"<<n-queue.size();return false;
		}
		SetIsos(IsoLines(m_generation_graph_heights,m_generation_histogram),true,true);
	}
	if(originalHeights.isEmpty()) for(int i=0;i<n;++i) originalHeights.append(m_generation_graph_heights[i]);
	qint64 msIsos = timer.elapsed();

	// Images
	ExportIsosSVG(prefix + "isos.svg");
	// Use one numeric field for both scientific measurements and PNG encoding.
	IsoLines sourceIsos(m_generation_graph_heights,m_generation_histogram);
	double sourceMin,sourceMax; sourceIsos.GetRange(sourceMin,sourceMax);
	int fieldX,fieldY; get_pixel_sizes_for_box(m_generation_box,512,512,fieldX,fieldY);
	HeightField field=IsoLineTerrain(m_isos).InterpolateField(m_uiw.iso_view->ViewRect(),fieldX,fieldY);
	if (!ExportNumericField(field,prefix,sourceMin,sourceMax,m_min_height,m_max_height,&m_generation_mask))
	{
		writeStatus("invalid\n");
		return false;
	}
	ExportNoise(prefix + "proba.png");
	QImageReader terrainReader(prefix + "terrain.png");
	QImageReader probaReader(prefix + "proba.png");
	QSvgRenderer svg(prefix + "isos.svg");
	if (terrainReader.read().isNull() || probaReader.read().isNull() || !svg.isValid())
	{
		writeStatus("invalid\n");
		qCritical() << "[River] Missing or undecodable visual artifact" << prefix;
		return false;
	}

	// Graph data for the metrics (scripts/metrics.py)
	QHash<int, int> riverIndex;
	QHash<int, double> riverElevation;
	for (int k = 0; k < riverNodes.size(); ++k)
	{
		riverIndex[riverNodes[k].node] = k;
		riverElevation[riverNodes[k].node] = riverNodes[k].elevation;
	}

	QFile nodesFile(prefix + "nodes.csv");
	if (nodesFile.open(QIODevice::WriteOnly | QIODevice::Text))
	{
		QTextStream out(&nodesFile);
		out << "id,x,y,p,coast,river_index,target_elevation,rank,height,height_original"
			<< (useBand ? ",band\n" : "\n");
		for (int i = 0; i < n; ++i)
		{
			Vector2 p = g.Position(i);
			out << i << ',' << p[0] << ',' << p[1] << ',' << m_generation_graph_proba[i] << ','
				<< (g.IsBorder(i) ? 1 : 0) << ',' << riverIndex.value(i, -1) << ','
				<< (riverIndex.contains(i) ? QString::number(riverElevation[i]) : QString()) << ','
				<< m_generation_graph_result[i] << ',' << m_generation_graph_heights[i] << ',' << originalHeights[i];
			if (useBand)
				out << ',' << seedKind.value(i, 0); // 1 = band, 2 = corridor
			out << '\n';
		}
	}
	else
	{
		qCritical() << "[River] Cannot export" << nodesFile.fileName();
		return false;
	}
	nodesFile.close();
	if (nodesFile.error() != QFileDevice::NoError)
		return false;

	QFile edgesFile(prefix + "edges.csv");
	if (edgesFile.open(QIODevice::WriteOnly | QIODevice::Text))
	{
		QTextStream out(&edgesFile);
		out << "a,b\n";
		for (int i = 0; i < n; ++i)
		{
			for (int j : g.Neighbours(i))
			{
				if (i < j)
					out << i << ',' << j << '\n';
			}
		}
	}
	else
	{
		qCritical() << "[River] Cannot export" << edgesFile.fileName();
		return false;
	}
	edgesFile.close();
	if (edgesFile.error() != QFileDevice::NoError)
		return false;

	QFile infoFile(prefix + "run_info.txt");
	if (infoFile.open(QIODevice::WriteOnly | QIODevice::Text))
	{
		QTextStream out(&infoFile);
		out << "mode=" << mode << '\n'
			<< "bank_width=" << bankWidth << '\n'
			<< "bank_changed_nodes=" << bankResult.changed << '\n'
			<< "bank_raised_nodes=" << bankResult.raised << '\n'
			<< "bank_max_change=" << bankResult.maximumChange << '\n'
			<< "ms_bank_adaptation=" << msBank << '\n'
			<< "probability_file=" << probabilityFile << '\n'
			<< "profile_policy=" << (repairProfile?"explicit-repair":"strict") << '\n'
			<< "max_projection_distance=" << maxSnap << '\n'
			<< "max_projection_allowed=" << 3*g.Radius() << '\n'
			<< "seed=" << seed << '\n'
			<< "spread_delay_levels=" << spreadDelayLevels << '\n'
			<< "spread_delay_ranks=" << spreadDelayRanks << '\n'
			<< "band_inner_m=" << first.inner << '\n'
			<< "band_outer_m=" << first.outer << '\n'
			<< "band_offset_bins=" << first.offset << '\n'
			<< "band_spacing_m=" << first.spacing << '\n'
			<< "seed_bands=" << bandSpecs.join(';') << '\n'
			<< "band_nodes=" << bandNodeCount << '\n'
			<< "corridor_nodes=" << corridorNodeCount << '\n'
			<< "band_unreached=" << bandUnreached << '\n'
			<< "band_max_target_shift=" << bandMaxShift << '\n'
			<< "river_file=" << riverFile << '\n'
			<< "nodes=" << n << '\n'
			<< "poisson_radius=" << g.Radius() << '\n'
			<< "river_points=" << river.size() << '\n'
			<< "river_points_raised_D2=" << corrected << '\n'
			<< "river_nodes=" << riverNodes.size() << '\n'
			<< "river_gaps_D4=" << gaps << '\n'
			<< "seeds_activated_on_target=" << stats.activatedOnTarget << '\n'
			<< "seeds_already_assigned=" << stats.alreadyAssigned << '\n'
			<< "seeds_forced_early=" << stats.forcedEarly << '\n'
			<< "ms_graph=" << msGraph << '\n'
			<< "ms_growth=" << msGrowth << '\n'
			<< "ms_isolines=" << msIsos << '\n';
		out << "histogram_keys=";
		for (int i = 0; i < h.GetSize(); ++i)
			out << (i ? ";" : "") << m_generation_histogram.GetKey(i);
		out << "\nhistogram_counts=";
		for (int i = 0; i < h.GetSize(); ++i)
			out << (i ? ";" : "") << h.Value(i);
		out << '\n';
	}
	else
	{
		qCritical() << "[River] Cannot export" << infoFile.fileName();
		return false;
	}
	infoFile.close();
	if (infoFile.error() != QFileDevice::NoError)
		return false;

	qInfo() << "[River]" << mode << "seed" << seed << ":" << riverNodes.size() << "river nodes," << gaps << "gaps,"
		<< stats.activatedOnTarget << "on target," << stats.alreadyAssigned << "already assigned," << stats.forcedEarly << "forced";
	return writeStatus("complete\n");
}
