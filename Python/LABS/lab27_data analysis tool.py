# Lab 27 - Data Analysis Tool (NumPy statistics, variance, std deviation, boolean indexing)

import numpy as np


def read_float(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("[ERROR] Please enter a valid number.")


def read_count(prompt):
    """Keep asking until the user enters a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("[ERROR] The number of values must be at least 1.")
        except ValueError:
            print("[ERROR] Please enter a whole number.")


print("==================================================")
print("              DATA ANALYSIS TOOL")
print("==================================================")

# 1. Read dataset values
n = read_count("How many numerical values (n)? ")
values = []
for i in range(1, n + 1):
    values.append(read_float(f"Enter value {i}: "))

data = np.array(values, dtype=float)

# 2. Compute statistical and variation measures
total = np.sum(data)
mean = np.mean(data)
minimum = np.min(data)
maximum = np.max(data)
variance = np.var(data)
std_dev = np.std(data)

print("--------------------------------------------------")
print("Dataset            :", data)
print(f"Sum                : {total:.2f}")
print(f"Mean (average)     : {mean:.2f}")
print(f"Minimum            : {minimum:.2f}")
print(f"Maximum            : {maximum:.2f}")
print(f"Variance (np.var)  : {variance:.2f}")
print(f"Std Dev (np.std)   : {std_dev:.2f}")

# 3. Spread insight and boolean filtering
print("--------------------------------------------------")
if std_dev < 10:
    print("Spread Insight: LOW variation (values stay close to the mean).")
else:
    print("Spread Insight: HIGH variation (values are widely spread out).")

above_mean = data[data > mean]
print("Values above the mean:", above_mean)
print("Count of values above the mean:", above_mean.size)
print("==================================================")
