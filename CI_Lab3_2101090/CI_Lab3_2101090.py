# ------------------------------------------------------------
# Lab Assignment #03 - CSE473: Computational Intelligence
# Author: Youssef EzzEdlin AbdelRaouf (2101090)
# Objective: Visualize mathematical functions as contour plots
# ------------------------------------------------------------

import numpy as np
import matplotlib.pyplot as plt

# ---- 1. Create grid ----
x = np.linspace(-1, 8, 400)
y = np.linspace(-1, 8, 400)
X, Y = np.meshgrid(x, y)

# ---- 2. Define functions ----
F = np.sin(X)**2 + np.cos(Y)**2
G1 = 9/np.sqrt((X-2)**2 + (Y-4)**2) + 12/np.sqrt((X-5)**2 + (Y-2)**2) + 25/np.sqrt((X-4)**2 + (Y-5)**2)
G2 = np.sqrt((X-2)**2 + (Y-4)**2)/9 + np.sqrt((X-5)**2 + (Y-2)**2)/12 + np.sqrt((X-4)**2 + (Y-5)**2)/25

# ---- 3. Plot contour for F(x, y) ----
plt.figure(figsize=(8,6))
contour = plt.contourf(X, Y, F, levels=50, cmap='viridis')
plt.colorbar(contour)
plt.title('F(x, y) = sin²(x) + cos²(y)')
plt.xlabel('x')
plt.ylabel('y')

# Find approximate minima and maxima (for visual marking)
min_idx = np.unravel_index(np.argmin(F), F.shape)
max_idx = np.unravel_index(np.argmax(F), F.shape)
plt.scatter(X[min_idx], Y[min_idx], color='red', label='Min')
plt.scatter(X[max_idx], Y[max_idx], color='white', label='Max')
plt.legend()
plt.show()

# ---- 4. Plot contour for G1(x, y) ----
plt.figure(figsize=(8,6))
contour = plt.contourf(X, Y, G1, levels=100, cmap='plasma')
plt.colorbar(contour)
plt.title('G₁(x, y)')
plt.xlabel('x')
plt.ylabel('y')

min_idx = np.unravel_index(np.argmin(G1), G1.shape)
max_idx = np.unravel_index(np.argmax(G1), G1.shape)
plt.scatter(X[min_idx], Y[min_idx], color='red', label='Min')
plt.scatter(X[max_idx], Y[max_idx], color='white', label='Max')
plt.legend()
plt.show()

# ---- 5. Plot contour for G2(x, y) ----
plt.figure(figsize=(8,6))
contour = plt.contourf(X, Y, G2, levels=100, cmap='coolwarm')
plt.colorbar(contour)
plt.title('G₂(x, y)')
plt.xlabel('x')
plt.ylabel('y')

min_idx = np.unravel_index(np.argmin(G2), G2.shape)
max_idx = np.unravel_index(np.argmax(G2), G2.shape)
plt.scatter(X[min_idx], Y[min_idx], color='red', label='Min')
plt.scatter(X[max_idx], Y[max_idx], color='white', label='Max')
plt.legend()
plt.show()

# ------------------------------------------------------------
# End of Script
# ------------------------------------------------------------

