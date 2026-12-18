# Lab 26 - Image Data Processing (2D arrays, indexing, slicing, copy, reshape)

import numpy as np


def read_int(prompt, low, high):
    """Keep asking until the user enters a whole number between low and high."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print(f"[ERROR] Please enter a whole number between {low} and {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"[ERROR] Value out of bounds. Enter a number between {low} and {high}.")


print("==================================================")
print("            IMAGE DATA PROCESSING")
print("==================================================")

# 1. Build the 4x4 pixel grid
pixels = np.arange(10, 170, 10).reshape(4, 4)
print("4x4 pixel grid:")
print(pixels)
print("Shape  :", pixels.shape)
print("ndim   :", pixels.ndim)

# 2. Pixel indexing and column slicing
print("--------------------------------------------------")
print("Top-left pixel     [0, 0]   :", pixels[0, 0])
print("Bottom-right pixel [-1, -1] :", pixels[-1, -1])

row = read_int("Enter row index (0-3): ", 0, 3)
col = read_int("Enter column index (0-3): ", 0, 3)
print(f"Pixel value at [{row}, {col}] :", pixels[row, col])

col_index = read_int("Enter column index to extract (0-3): ", 0, 3)
print(f"Entire column {col_index} :", pixels[:, col_index])

# 3. Safe region cropping (copy so the original is not modified)
print("--------------------------------------------------")
crop = pixels[0:2, 0:2].copy()
print("Cropped 2x2 patch (top-left):")
print(crop)

brightness = read_int("Enter brightness value to add (0-100): ", 0, 100)
crop = crop + brightness
print("Brightened crop:")
print(crop)
print("Original grid after brightening the crop (unchanged):")
print(pixels)

# 4. Reshape, transpose and flatten
print("--------------------------------------------------")
reshaped = pixels.reshape(2, 8)
print("Reshaped to 2x8:")
print(reshaped)
print("Transpose of the 4x4 grid (.T):")
print(pixels.T)
flat = pixels.flatten()
print("Flattened 1D array:", flat)
print("Flattened shape   :", flat.shape)
print("==================================================")
