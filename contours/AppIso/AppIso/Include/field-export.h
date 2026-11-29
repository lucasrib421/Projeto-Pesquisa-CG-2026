#pragma once
#include "heightfield.h"

bool ExportNumericField(const HeightField&, const QString& prefix,
    double sourceMin, double sourceMax, double displayMin, double displayMax,
    const ScalarField2* mask = nullptr);
int RunFieldRegression(const QString& prefix);
