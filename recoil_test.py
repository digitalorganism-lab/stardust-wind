import numpy as np
import matplotlib.pyplot as plt


def simulate_recoil(damping, stiffness=10.0, mass=1.0, initial_velocity=5.0):
    dt = 0.01
    time = np.arange(0, 5, dt)
    x = 0.0
    v = initial_velocity
    positions = []

    for t in time:
        # F = ma -> a = F/m
        # F = -k*x - c*v
        acc = (-stiffness * x - damping * v) / mass
        v += acc * dt
        x += v * dt
        positions.append(x)
    
    return time, positions

# Constants
K = 10.0
M = 1.0
# Critical damping: c = 2 * sqrt(m * k)
C_CRITICAL = 2 * np.sqrt(M * K)

plt.figure(figsize=(10, 6))

# Underdamped (c < C_crit)
# Critically damped (c = C_crit)
# Overdamped (c > C_crit)
for d, label in [
    (C_CRITICAL * 0.2, 'Underdamped (Light)'),
    (C_CRITICAL, 'Critically Damped'),
    (C_CRITICAL * 2.0, 'Overdamped')
]:
    t, p = simulate_recoil(damping=d, stiffness=K, mass=M)
    plt.plot(t, p, label=label)

plt.title(f'Recoil Analysis (k={K}, m={M})')
plt.xlabel('Time')
plt.ylabel('Position')
plt.axhline(0, color='black', lw=1)
plt.legend()
plt.grid(True)
plt.savefig('recoil_plot.png')
print(f'Critical damping value: {C_CRITICAL}')
print('Plot saved as recoil_plot.png')