#include "main-window.h"
#include "growth-regression.h"
#include "field-export.h"
#include <cmath>

#include <QtCore/QCommandLineParser>
#include <QtCore/QTimer>
#include <QtGui/QScreen>

int main(int argc, char *argv[])
{
	QApplication app(argc, argv);
	//srand(time(NULL));

	// Batch mode: generate one figure of the paper, or run the river experiment, then quit.
	QCommandLineParser parser;
	parser.addHelpOption();
	QCommandLineOption growthTestOption("self-test-growth", "Run actual generator regression fixtures and quit.");
	parser.addOption(growthTestOption);
	QCommandLineOption fieldTestOption("self-test-field", "Export and verify a two-axis ramp and quit.");
	parser.addOption(fieldTestOption);
	QCommandLineOption figureOption("figure", "Generate figure <n> of the paper and quit (supported: 11).", "n");
	QCommandLineOption experimentOption("experiment", "Run the river experiment and quit: baseline, control, reserve, passive or channel.", "mode");
	QCommandLineOption riverOption("river", "River CSV for --experiment: x,y in meters, elevation normalized to [0,1], from mouth to source.", "file");
	QCommandLineOption seedOption("seed", "Random seed for --experiment (default: 239, as the original code).", "n", "239");
	QCommandLineOption delayOption("spread-delay", "For --experiment channel: height levels before a river node spreads the growth (default: -1 = never).", "levels", "-1");
	QCommandLineOption outOption("out", "Output folder (default: Figures/).", "folder", "Figures/");
	QCommandLineOption stayOption("stay", "Keep the window open after --figure or --experiment.");
	QCommandLineOption probabilityOption("probability-map", "Custom baseline P map (default: Figure 11).", "file");
	QCommandLineOption repairOption("repair-profile", "Explicitly allow raising nonmonotonic input elevations (legacy policy).");
	QCommandLineOption bankOption("bank-width", "Experimental bank transition width in XY meters; 0 disables it.","meters","0");
	QCommandLineOption bandOption("seed-band", "For --experiment channel: bank band seeded from the drawn river, "
		"as inner,outer,offset[,spacing] (meters from the polyline, extra histogram bins over the bed, "
		"optional spacing in meters of corridors linking the band to the bed), e.g. 20,40,1 or 20,40,1,50.", "inner,outer,offset[,spacing]");
	parser.addOptions({ probabilityOption, repairOption, bankOption, bandOption });
	parser.addOptions({ figureOption, experimentOption, riverOption, seedOption, delayOption, outOption, stayOption });
	parser.process(app);
	if (parser.isSet(growthTestOption))
		return RunGrowthRegression();
	if (parser.isSet(fieldTestOption))
	{
		QString folder=parser.value(outOption);
		if (!folder.endsWith('/')) folder+='/';
		return RunFieldRegression(folder);
	}

	const bool figure = parser.isSet(figureOption);
	const bool experiment = parser.isSet(experimentOption);
	QString outFolder = parser.value(outOption);
	if (!outFolder.endsWith('/'))
		outFolder += '/';
	if (figure && experiment)
	{
		qCritical() << "Use either --figure or --experiment, not both";
		return 2;
	}
	if (figure && parser.value(figureOption) != "11")
	{
		qCritical() << "Unsupported figure:" << parser.value(figureOption) << "(supported: 11)";
		return 2;
	}
	bool seedOk;
	const int seed = parser.value(seedOption).toInt(&seedOk);
	if (!seedOk)
	{
		qCritical() << "Invalid seed:" << parser.value(seedOption);
		return 2;
	}
	bool delayOk;
	const double spreadDelay = parser.value(delayOption).toDouble(&delayOk);
	if (!delayOk || !std::isfinite(spreadDelay))
	{
		qCritical() << "Invalid spread delay:" << parser.value(delayOption);
		return 2;
	}
	const bool stay = parser.isSet(stayOption);
	bool bankOk;
	double bankWidth=parser.value(bankOption).toDouble(&bankOk);
	if(!bankOk || !std::isfinite(bankWidth) || bankWidth<0 || bankWidth>500) return 2;
	// --seed-band may be repeated (experiment 7: several bands at once)
	QVector<SeedBand> bands;
	for (const QString& spec : parser.values(bandOption))
	{
		const QStringList parts = spec.split(',');
		SeedBand b;
		bool ok1 = false, ok2 = false, ok3 = false, ok4 = true, ok5 = true, ok6 = true, ok7 = true;
		if (parts.size() == 3 || parts.size() == 4 || parts.size() == 6 || parts.size() == 7)
		{
			b.inner = parts[0].toDouble(&ok1);
			b.outer = parts[1].toDouble(&ok2);
			b.offset = parts[2].toInt(&ok3);
			if (parts.size() >= 4)
				b.spacing = parts[3].toDouble(&ok4);
			if (parts.size() >= 6)
			{
				b.coastClearance = parts[4].toDouble(&ok5);
				b.coastOffset = parts[5].toInt(&ok6);
			}
			if (parts.size() == 7)
				b.corridorHalfWidth = parts[6].toDouble(&ok7);
		}
		if (!(ok1 && ok2 && ok3 && ok4 && ok5 && ok6 && ok7) || !std::isfinite(b.inner) || !std::isfinite(b.outer) || !std::isfinite(b.spacing)
			|| !std::isfinite(b.coastClearance) || !std::isfinite(b.corridorHalfWidth) || b.inner < 0 || b.outer <= b.inner
			|| b.outer > 500 || b.offset < 0 || b.spacing < 0 || b.coastClearance < 0 || b.coastOffset < 0 || b.corridorHalfWidth < 0)
		{
			qCritical() << "Invalid --seed-band (expected inner,outer,offset[,spacing[,coast-distance,coast-offset[,corridor-half-width]]]):" << spec;
			return 2;
		}
		bands.append(b);
	}

	MainWindow mainWin;

    // Open on the second screen if there is one, otherwise the main screen.
    const QList<QScreen*> screens = QGuiApplication::screens();
    QScreen* targetScreen = (screens.size() > 1) ? screens.at(1) : QGuiApplication::primaryScreen();

    mainWin.move(targetScreen->availableGeometry().topLeft());
    mainWin.showMaximized();

	int exitCode = 0;
	if (figure || experiment)
	{
		// Runs once the event loop has started, so the OpenGL widget is initialized.
		QTimer::singleShot(0, &mainWin, [&]() {
			if (figure)
			{
				mainWin.GenerateFigure11(outFolder);
				qInfo() << "Figure 11 written to" << outFolder;
			}
			else if (mainWin.RunRiverExperiment(parser.value(experimentOption), parser.value(riverOption), seed, outFolder, spreadDelay,
				parser.value(probabilityOption), parser.isSet(repairOption), bankWidth, bands))
				qInfo() << "Experiment written to" << outFolder;
			else
				exitCode = 1;

			if (!stay || exitCode != 0)
				app.exit(exitCode);
		});
	}
	const int loopCode = app.exec();
	return exitCode != 0 ? exitCode : loopCode;
}
