#T-distribution
import scipy.stats as stats
import math

mean = 240
std = 25
n = 10
df = n - 1
alpha = 0.025
t = stats.t.ppf(1 - alpha, df)

moe = t * (std / math.sqrt(n))

lower = mean - moe
upper = mean + moe

print(f"Confidence Interval: ({lower:.2f}, {upper:.2f})")


#Z-distribution
from scipy import stats
import numpy as np

mean = 4.63
std_dev = 0.54
n = 50
z = 1.960

se = std_dev / np.sqrt(n)
moe = z * se

lower = mean - moe
upper = mean + moe

print(f"Confidence Interval: ({lower:.3f}, {upper:.3f})")