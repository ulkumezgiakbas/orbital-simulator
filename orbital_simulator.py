import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Constants
G = 6.67430e-11  # Gravitational constant
M_sun = 1.989e30  # Mass of the Sun (kg)
dt = 60 * 60  # Time step: 1 hour
num_steps = 2000
AU = 1.496e11  # Astronomical Unit (meters)

# Planetary data: name, orbit radius (AU), orbital velocity (m/s), display color
planets_data = [
    {"name": "Mercury", "radius": 0.387 * AU, "velocity": 47.4e3, "color": "gray"},
    {"name": "Venus", "radius": 0.723 * AU, "velocity": 35.0e3, "color": "orange"},
    {"name": "Earth", "radius": 1.0 * AU, "velocity": 29.78e3, "color": "blue"},
    {"name": "Mars", "radius": 1.524 * AU, "velocity": 24.077e3, "color": "red"}
]

# Initialize planetary positions and velocities
for planet in planets_data:
    planet["x"] = planet["radius"]
    planet["y"] = 0
    planet["vx"] = 0
    planet["vy"] = planet["velocity"]
    planet["positions"] = []

# Simulation loop
for _ in range(num_steps):
    for planet in planets_data:
        x, y = planet["x"], planet["y"]
        r = np.sqrt(x**2 + y**2)
        ax = -G * M_sun * x / r**3
        ay = -G * M_sun * y / r**3

        planet["vx"] += ax * dt
        planet["vy"] += ay * dt
        planet["x"] += planet["vx"] * dt
        planet["y"] += planet["vy"] * dt

        planet["positions"].append((planet["x"], planet["y"]))

# Plot setup
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-1.6 * AU, 1.6 * AU)
ax.set_ylim(-1.6 * AU, 1.6 * AU)
ax.set_title("Solar System Simulation")
ax.set_xlabel("X (m)")
ax.set_ylabel("Y (m)")

# Draw the Sun
ax.plot(0, 0, 'o', color='gold', markersize=12, label='Sun')

# Initialize graphical elements
planet_artists = []
orbit_lines = []
labels = []

for planet in planets_data:
    plot, = ax.plot([], [], 'o', color=planet["color"], label=planet["name"])
    orbit, = ax.plot([], [], '-', color=planet["color"], linewidth=0.5)
    label = ax.text(0, 0, '', fontsize=7, color=planet["color"])
    planet_artists.append(plot)
    orbit_lines.append(orbit)
    labels.append(label)

x_datas = [[] for _ in planets_data]
y_datas = [[] for _ in planets_data]

def update(frame):
    for i, planet in enumerate(planets_data):
        x, y = planet["positions"][frame]
        planet_artists[i].set_data([x], [y])
        x_datas[i].append(x)
        y_datas[i].append(y)
        orbit_lines[i].set_data(x_datas[i], y_datas[i])
        labels[i].set_position((x + 1e9, y + 1e9))
        labels[i].set_text(planet["name"])
    return planet_artists + orbit_lines + labels

ani = FuncAnimation(fig, update, frames=num_steps, interval=20, blit=True)
plt.legend()
plt.show()
