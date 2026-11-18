#pragma once

#include <cmath>
#include <vector>

// Complete growth must assign exactly one integer rank in [0, count) per node.
// In particular, isfinite alone does not reject Math::Infinity (DBL_MAX).
template <typename ValueAt>
bool HasCompleteRanks(int count, ValueAt valueAt)
{
	if (count <= 0)
		return false;
	std::vector<bool> seen(static_cast<std::size_t>(count), false);
	for (int i = 0; i < count; ++i)
	{
		const double value = valueAt(i);
		if (!std::isfinite(value) || value < 0 || value >= count || std::trunc(value) != value)
			return false;
		const auto rank = static_cast<std::size_t>(value);
		if (seen[rank])
			return false;
		seen[rank] = true;
	}
	return true;
}
