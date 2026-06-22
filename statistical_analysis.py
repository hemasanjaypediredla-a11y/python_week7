import pandas as pd
import numpy as np
from scipy import stats

# Load Data
df = pd.read_csv("business_data.csv")

# Descriptive Statistics
print("Mean Sales:", df["Sales"].mean())
print("Median Sales:", df["Sales"].median())
print("Mode Sales:", df["Sales"].mode()[0])
print("Standard Deviation:", df["Sales"].std())

# Correlation
corr = df["Marketing"].corr(df["Sales"])
print("\nCorrelation:", round(corr, 2))

# Hypothesis Test (T-Test)
t_stat, p_value = stats.ttest_ind(
    df["Marketing"],
    df["Sales"]
)

print("\nT-Statistic:", round(t_stat, 2))
print("P-Value:", p_value)

# Confidence Interval
mean = df["Sales"].mean()
sem = stats.sem(df["Sales"])

ci = stats.t.interval(
    0.95,
    len(df["Sales"])-1,
    loc=mean,
    scale=sem
)

print("\n95% Confidence Interval:")
print(ci)

# Save Results
with open("hypothesis_tests_results.txt","w") as f:
    f.write(f"Correlation: {corr}\n")
    f.write(f"P-value: {p_value}\n")
    f.write(f"Confidence Interval: {ci}\n")

print("\nAnalysis Completed Successfully!")