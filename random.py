
import numpy as np
import matplotlib.pyplot as plt

# Get number of steps from command-line argument
n = 100

# Number of walkers
walkers = 500

# ==========================================
# QUESTION 2: SINGLE RANDOM WALK
# ==========================================

position = np.zeros(n + 1)

for i in range(1, n + 1):
    step = np.random.choice([-1, 1])
    position[i] = position[i - 1] + step

plt.figure(figsize=(9, 5))
plt.plot(range(n + 1), position)
plt.xlabel("Step Number")
plt.ylabel("Position")
plt.title("Single Random Walk")
plt.grid()
plt.savefig("single_random_walk.png")
# ==========================================
# QUESTION 3: 500 RANDOM WALKERS
# ==========================================

positions = np.zeros((walkers, n + 1))

for i in range(walkers):
    for j in range(1, n + 1):
        step = np.random.choice([-1, 1])
        positions[i, j] = positions[i, j - 1] + step

# Calculate averages
mean_displacement = np.mean(positions, axis=0)
mean_squared_displacement = np.mean(positions**2, axis=0)

# Plot mean displacement
plt.figure(figsize=(9, 5))
plt.plot(range(n + 1), mean_displacement)
plt.xlabel("Step Number")
plt.ylabel("Mean Displacement")
plt.title("Mean Displacement of 500 Walkers")
plt.grid()
plt.savefig("mean_displacement.png")

# Plot mean squared displacement
plt.figure(figsize=(9, 5))
plt.plot(range(n + 1), mean_squared_displacement)
plt.xlabel("Step Number")
plt.ylabel("Mean Squared Displacement")
plt.title("Mean Squared Displacement of 500 Walkers")
plt.grid()
plt.savefig("mean_squared_displacement.png")
