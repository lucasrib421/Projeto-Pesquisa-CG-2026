#include "rank-validation.h"

#include <initializer_list>
#include <iostream>
#include <limits>

bool check(std::initializer_list<double> values)
{
	const std::vector<double> ranks(values);
	return HasCompleteRanks(static_cast<int>(ranks.size()), [&](int i) { return ranks[i]; });
}

int main()
{
	const bool cases[] = {
		check({2, 0, 1}),
		!check({0, 1, std::numeric_limits<double>::max()}), // finite unassigned sentinel
		!check({0, -1, 2}), // reserved sentinel
		!check({0, 1, 1}), // duplicate and missing rank
		!check({0, 1, 3}), // out of range
		!check({0, 1, 1.5}),
		!check({0, 1, std::numeric_limits<double>::quiet_NaN()}),
		!check({0, 1, std::numeric_limits<double>::infinity()}),
		!check({}),
	};
	for (bool passed : cases)
		if (!passed)
			return 1;
	std::cout << "9 rank-validation cases passed\n";
}
