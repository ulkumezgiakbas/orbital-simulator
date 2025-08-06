# 🌍 OrbitalSim – Solar System Orbit Simulation

**OrbitalSim** is a Python-based simulation that visualizes the orbital motion of inner planets (Mercury, Venus, Earth, Mars) around the Sun using Newtonian mechanics and `matplotlib.animation`.

This project was developed as an educational and portfolio piece by [Ezgi Akbaş](https://github.com/ulkumezgiakbas), combining physics, animation, and Python visualization to represent planetary motion in a 2D plane.

---

## 🛰️ Features

- Animates the real-time elliptical orbits of:
  - 🌑 Mercury
  - 🟤 Venus
  - 🌍 Earth
  - 🔴 Mars
- Uses Newton's Law of Universal Gravitation
- Distance from the Sun displayed in real time
- Labels for each planet
- Custom colors and orbital trails
- Simulation powered by NumPy & Matplotlib

---

## 🧠 Physics Model

Each planet is treated as a point mass orbiting the Sun under gravitational force. Acceleration is computed using:
F = G * (M_sun * m) / r² → a = F / m = G * M_sun / r²

where:
- `G` is the gravitational constant  
- `M_sun` is the mass of the Sun  
- `r` is the distance from the Sun to the planet  
- The simulation uses basic Euler integration to update velocity and position.

---

## 🛠️ Tech Stack

- Python 3.x
- NumPy
- Matplotlib

---

## 🚀 Getting Started

### 1. Clone the repository

git clone https://github.com/ulkumezgiakbas/OrbitalSim.git
cd OrbitalSim
Install dependencies * pip install numpy matplotlib
Run the simulation * python orbital_simulator.py
Preview:

<img width="963" height="644" alt="Screenshot 2025-08-06 at 13 06 41" src="https://github.com/user-attachments/assets/f4503f5c-8ea8-4b2b-8795-5de11c0e8cee" />

License
This project is licensed under the MIT License – feel free to fork and build on it.

Author
👩‍💻 Ezgi Akbaş
AI & ML developer | Engineering student | Cosmic enthusiast 🌌
