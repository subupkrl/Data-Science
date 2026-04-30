import numpy as np
import scipy.stats as stats

cc = 1200  # control clicks
ci = 10000  # control impressions

tc = 1500  # test clicks
ti = 10000  # test impressions

ctr_c = cc / ci
ctr_t = tc / ti

table = np.array([[cc, ci - cc],
                  [tc, ti - tc]])

chi2, p, _, _ = stats.chi2_contingency(table)

print(f"Control CTR: {ctr_c:.2%}")
print(f"Test CTR: {ctr_t:.2%}")
print(f"Chi-Square Test p-value: {p:.5f}")

if p < 0.05:
    print("The difference is statistically significant.Implement the new recommendation system.")
else:
    print("No significant difference. Further testing needed.")