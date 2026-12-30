import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

m, c2 = 0.5, 3.0                      
gap = c2 / np.hypot(1, m)          
normal = np.array([-m, 1]) / np.hypot(1, m)
d = np.radians(30)                  

def on_sphere(lat, lon):
    return (np.cos(lat) * np.cos(lon),
            np.cos(lat) * np.sin(lon),
            np.sin(lat) * np.ones_like(lon))

fig = plt.figure(figsize=(12, 6))

# Flat plane
ax1 = fig.add_subplot(1, 2, 1)
x = np.linspace(-8, 8, 100)
ax1.plot(x, m * x, "tab:blue")
ax1.plot(x, m * x + c2, "tab:red")
ax1.set_aspect("equal")
dot_a, = ax1.plot([], [], "o", color="tab:blue", markersize=10)
dot_b, = ax1.plot([], [], "o", color="tab:red", markersize=10)
link, = ax1.plot([], [], "k--")

# Sphere
ax2 = fig.add_subplot(1, 2, 2, projection="3d")
u, v = np.meshgrid(np.linspace(0, 2 * np.pi, 30), np.linspace(-np.pi / 2, np.pi / 2, 16))
ax2.plot_wireframe(*on_sphere(v, u), color="lightgray", linewidth=0.5)
t = np.linspace(0, 2 * np.pi, 200)
ax2.plot(*on_sphere(0 * t, t), color="black")           # equator
for lon, color in ((0, "tab:blue"), (d, "tab:red")):    # two great circles
    ax2.plot(np.cos(t) * np.cos(lon), np.cos(t) * np.sin(lon), np.sin(t), color=color)
ball_a, = ax2.plot([], [], [], "o", color="tab:blue", markersize=10)
ball_b, = ax2.plot([], [], [], "o", color="tab:red", markersize=10)
ax2.set_box_aspect((1, 1, 1))
ax2.set_axis_off()

def update(frame):
    p = min(frame / 130, 1)           # 0 to 1, then pause at the end

    # Flat plane: dots move, gap stays the same
    a = np.array([-7 + 12 * p, m * (-7 + 12 * p)])
    b = a + gap * normal
    dot_a.set_data([a[0]], [a[1]])
    dot_b.set_data([b[0]], [b[1]])
    link.set_data([a[0], b[0]], [a[1], b[1]])
    ax1.set_title(f"Flat plane: gap = {gap:.2f}")

 
    lat = p * np.pi / 2
    for ball, lon in ((ball_a, 0), (ball_b, d)):
        px, py, pz = on_sphere(lat, lon)
        ball.set_data_3d([px], [py], [pz])
    sep = np.degrees(np.arccos(np.clip(np.sin(lat)**2 + np.cos(lat)**2 * np.cos(d), -1, 1)))
    ax2.set_title(f"Sphere: gap = {sep:.1f} degrees")
    ax2.view_init(elev=30, azim=frame * 2)

ani = FuncAnimation(fig, update, frames=180, interval=40)
plt.tight_layout()
plt.show()