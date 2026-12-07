import numpy as np
from matplotlib import pyplot as plt

# Given values from Assignment 7
v0 = 4.0          # Initial velocity (m/s)
m = 70.0           # Mass of cyclist and bicycle (kg)
P = 400.0          # Power output (W)
dt = 0.1           # Time step (s)
t_end = 200.0      # Total simulation time (s)

# Given values for Assignment 8
CD = 0.9           # Drag coefficient
A = 0.33           # Cross-sectional area (m^2)
rho = 1.2          # Air density (kg/m^3); assumed because not specified
eta = 2.0e-5       # Dynamic viscosity of air (Pa*s)
h = 2.0            # Length scale specified in the problem (m)

# Time values
t = np.arange(0, t_end + dt, dt)

def cycling_with_drag(include_stokes=False):
    """Calculate cyclist velocity using Euler's method."""
    v = np.zeros(len(t))
    v[0] = v0
    
    for i in range(len(t) - 1):
        # Driving force for constant power: P = F*v
        driving_force = P / v[i]
        
        # Quadratic air resistance
        quadratic_drag = 0.5 * rho * CD * A * v[i]**2
        
        # Optional linear Stokes resistance
        stokes_drag = 0.0
        if include_stokes:
            stokes_drag = 6.0 * np.pi * eta * h * v[i]
            
        # Newton's second law
        acceleration = (driving_force - quadratic_drag - stokes_drag) / m
        
        # Euler update
        v[i + 1] = v[i] + acceleration * dt
    return v


# --------------------------------------------------
# Part 1a: Quadratic drag only
# --------------------------------------------------
v_quadratic = cycling_with_drag(include_stokes=False)

plt.figure()
plt.plot(t, v_quadratic, label="Quadratic drag")
plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")
plt.title("Cycling with Quadratic Air Drag")
plt.grid()
plt.legend()
plt.tight_layout()
plt.savefig("cycling_quadratic_drag.png", dpi=300)

print("Part 1a - Quadratic drag")
print("Initial velocity:", v_quadratic[0], "m/s")
print("Final velocity:", v_quadratic[-1], "m/s")


# --------------------------------------------------
# Part 1b: Quadratic drag + Stokes drag
# --------------------------------------------------
v_both = cycling_with_drag(include_stokes=True)

plt.figure()
plt.plot(t, v_both, label="Quadratic + Stokes drag")
plt.xlabel("Time (seconds)")
plt.ylabel("Velocity (m/s)")
plt.title("Cycling with Quadratic and Stokes Drag")
plt.grid()
plt.legend()
plt.tight_layout()
plt.savefig("cycling_stokes_drag.png", dpi=300)

print("\\nPart 1b - Quadratic and Stokes drag")
print("Initial velocity:", v_both[0], "m/s")
print("Final velocity:", v_both[-1], "m/s")
