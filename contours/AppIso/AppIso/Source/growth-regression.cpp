#include "growth-regression.h"
#include "river-generation.h"
#include "rank-validation.h"

int RunGrowthRegression()
{
	Random::R239 = Random(239);
	ScalarField2 mask(Box2(10), 64, 64, 0);
	for (int j = 0; j < mask.GetSizeY(); ++j)
		for (int i = 0; i < mask.GetSizeX(); ++i)
			if (Norm(mask.ArrayVertex(i, j)) < 8)
				mask(i, j) = 1;
	GraphPoisson graph(mask, .7);
	ScalarField2 probability(Box2(10), 32, 32, 1);
	QVector<IsoVectoGenerationRiver::Seed> ring;
	int deep = 0, coast = 0;
	for (int i = 0; i < graph.Size(); ++i)
	{
		if (graph.IsBorder(i)) { ++coast; continue; }
		bool adjacent = false;
		for (int neighbour : graph.Neighbours(i))
			adjacent = adjacent || graph.IsBorder(neighbour);
		if (adjacent) ring.append({i, 0});
		else ++deep;
	}
	if (coast == 0 || ring.isEmpty() || deep == 0)
	{
		qCritical() << "Growth fixture has no coast, ring or deep interior";
		return 1;
	}
	IsoVectoGenerationRiver valid(graph, probability, IsoVectoGenerationRiver::Mode::None, {}, 239);
	if (!valid.Generate()) return 1;
	IsoVectoGenerationRiver blocked(graph, probability, IsoVectoGenerationRiver::Mode::Channel, ring, 239);
	blocked.SetSpreadDelay(-1);
	if (blocked.Generate()) return 1;
	GraphPoisson ranks = blocked.Result();
	if (HasCompleteRanks(ranks.Size(), [&](int i) { return ranks[i]; })) return 1;
	qInfo() << "GROWTH_REGRESSION_PASS" << "nodes" << graph.Size() << "coast" << coast
		<< "ring" << ring.size() << "deep" << deep;
	return 0;
}
