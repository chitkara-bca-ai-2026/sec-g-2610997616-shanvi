# Lab 25 - Scientific Data Processing (NumPy arrays, attributes, vectorized math)

import numpy as np


def read_float(prompt):
    """Keep asking until the user enters a valid decimal number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("[ERROR] Please enter a valid decimal number.")


def read_count(prompt):
    """Keep asking until the user enters a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("[ERROR] The number of readings must be at least 1.")
        except ValueError:
            print("[ERROR] Please enter a whole number.")


print("==================================================")
print("        SCIENTIFIC DATA PROCESSING")
print("==================================================")

# 1. Create and inspect the NumPy array
n = read_count("How many experimental readings (n)? ")

values = []
for i in range(1, n + 1):
    values.append(read_float(f"Enter reading {i}: "))

readings = np.array(values, dtype=float)
baseline = np.zeros(n)

print("--------------------------------------------------")
print("Original readings :", readings)
print("Dimensions (ndim) :", readings.ndim)
print("Shape             :", readings.shape)
print("Total elements    :", readings.size)
print("Data type (dtype) :", readings.dtype)
print("Baseline array    :", baseline)

# 2. Vectorized adjustments (no loops)
offset = read_float("Enter adjustment value (offset): ")
factor = read_float("Enter multiplier value (factor): ")

print("--------------------------------------------------")
print("Readings + offset :", readings + offset)
print("Readings * factor :", readings * factor)
print("==================================================")
