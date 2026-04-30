import numpy as np
from statsmodels.stats.weightstats import ztest

data = [11.8] * 100  
population_mean = 12
population_std_dev = 0.5

z_statistic, p_value = ztest(data, value=population_mean)

print(f"Z-Statistic: {z_statistic:.4f}")
print(f"P-Value: {p_value:.4f}")

alpha = 0.05
if p_value < alpha:
    print("Reject the null hypothesis: The average battery life is different from 12 hours.")
else:
    print("Fail to reject the null hypothesis: The average battery life is not significantly different from 12 hours.")
    
    
import numpy as np
import scipy.stats as stats

n1 = 50
x1 = 75
s1 = 10

n2 = 60
x2 = 80
s2 = 12

D = 0
alpha = 0.05

z_score = ((x1 - x2) - D) / np.sqrt((s1**2 / n1) + (s2**2 / n2))
print('Z-Score:', np.abs(z_score))

z_critical = stats.norm.ppf(1 - alpha/2)
print('Critical Z-Score:',z_critical)

if np.abs(z_score) > z_critical:
    print("Reject the null hypothesis.")
else:
    print("Fail to reject the null hypothesis.")