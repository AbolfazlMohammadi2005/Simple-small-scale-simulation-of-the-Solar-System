import numpy as np
import matplotlib.pyplot as plt

G = 6.67430e-11  # Gravitational constant
n_bodies = 3  # Number of bodies

m = np.array([1.989e30, 5.972e24, 6.39e23])  # Mass of the bodies (kg): Sun, Earth, Mars
p = np.array([[0, 0], [1.496e11, 0], [2.279e11, 0]])  # Positions (m): Sun at origin, Earth and Mars at a distance
s = np.array([[0, 0], [0, 29.78e3], [0, 24.077e3]])  # Velocities (m/s): Earth and Mars have orbital velocities


def Newtonslawofgravity(m, p):
    n = len(m)  # Number of objects
    forces = np.zeros_like(p)  # Initial forces are zero
    for i in range(n):
        for j in range(n):
            if i != j:  # Do not calculate the force of an object on itself
                r_dv = p[j] - p[i]  # Distance vector
                r = np.linalg.norm(r_dv)  # Distance magnitude
                if r != 0:  # Avoid division by zero     #)(Very important)
                    f = G * m[i] * m[j] / r ** 2  # Force magnitude
                    forces[i] += f * r_dv / r  # Force vector
    return forces


def update_Position_and_Speed(p, s, forces, m, dt):
    s += forces / m[:, None] * dt  # Update Speed
    p += s * dt  # Update position
    return p, s


dt = 10000  # Time step (seconds)
num_steps = 50000  # Number of time steps
positions_history = []  # List to store positions for plotting

for step in range(num_steps):
    forces = Newtonslawofgravity(m, p)  # Calculate forces
    p, s = update_Position_and_Speed(p, s, forces, m, dt)  # Update positions and Speed
    positions_history.append(p.copy())  # Store positions
positions_history = np.array(positions_history)

plt.figure(figsize=(10, 10))
for i in range(n_bodies):
    plt.plot(positions_history[:, i, 0], positions_history[:, i, 1], label=f"Body {i + 1}")

plt.scatter(p[0, 0], p[0, 1], color="yellow", label="Sun ", s=850, edgecolors='black')  # Sun
plt.scatter(p[1, 0], p[1, 1], color="blue", label="Earth ", s=170, edgecolors='black')  # Earth
plt.scatter(p[2, 0], p[2, 1], color="red", label="Mars ", s=90, edgecolors='black')  # Mars

plt.xlabel('X Position (m)')
plt.ylabel('Y Position (m)')
plt.title('Orbital Paths of the Sun, Earth, and Mars')
plt.legend()
plt.grid(True)
plt.axis("equal")
plt.show()
