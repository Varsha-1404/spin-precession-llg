import os
import numpy as np
import matplotlib.pyplot as plt


def plot_bloch_sphere(traj_by_alpha):
    os.makedirs("figures", exist_ok=True)
    fig = plt.figure(figsize=(8, 7))
    ax = fig.add_subplot(111, projection="3d")

    u = np.linspace(0, 2 * np.pi, 40)
    v = np.linspace(0, np.pi, 20)
    xs = np.outer(np.cos(u), np.sin(v))
    ys = np.outer(np.sin(u), np.sin(v))
    zs = np.outer(np.ones_like(u), np.cos(v))
    ax.plot_wireframe(xs, ys, zs, color="lightgray", linewidth=0.5, alpha=0.6)

    ax.quiver(0, 0, 0, 0, 0, 1.25, color="black", linewidth=2.0, arrow_length_ratio=0.12)
    ax.text(0.05, 0.05, 1.28, "B (+z)", fontsize=11, fontweight="bold")

    colors = {0.0: "#1f77b4", 0.1: "#ff7f0e", 0.3: "#d62728"}
    for alpha in traj_by_alpha:
        traj = traj_by_alpha[alpha]
        label = f"alpha = {alpha:.1f}"
        if alpha == 0.0:
            label = "alpha = 0.0 (undamped)"
        ax.plot(traj[:, 0], traj[:, 1], traj[:, 2], color=colors[alpha], linewidth=1.8, label=label)

    start = traj_by_alpha[0.0][0]
    ax.scatter([start[0]], [start[1]], [start[2]], color="green", s=60, zorder=5, label="Initial spin (70 deg)")

    ax.set_xlabel("mx")
    ax.set_ylabel("my")
    ax.set_zlabel("mz")
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_zlim(-1.1, 1.2)
    ax.set_box_aspect([1, 1, 1.05])
    ax.set_title("Spin Precession and LLG Damping on the Bloch Sphere")
    ax.legend(loc="upper left", fontsize=9)
    ax.view_init(elev=22, azim=38)

    fig.tight_layout()
    fig.savefig("figures/bloch_sphere.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def plot_spin_components(times, traj_by_alpha):
    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(3, 1, figsize=(9, 7.5), sharex=True)
    names = ["mx", "my", "mz"]
    colors = {0.0: "#1f77b4", 0.1: "#ff7f0e", 0.3: "#d62728"}

    for idx in range(3):
        ax = axes[idx]
        for alpha in traj_by_alpha:
            traj = traj_by_alpha[alpha]
            ax.plot(times, traj[:, idx], color=colors[alpha], linewidth=1.6, label=f"alpha = {alpha:.1f}")
        ax.set_ylabel(names[idx], fontsize=11)
        ax.set_ylim(-1.1, 1.1)
        ax.grid(True, alpha=0.3)
        if idx == 0:
            ax.legend(loc="upper right", ncol=3, fontsize=9)

    axes[0].set_title("Spin Components vs Dimensionless Time (t = gamma * B * time)")
    axes[2].set_xlabel("Dimensionless time t")

    fig.tight_layout()
    fig.savefig("figures/spin_components.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def make_all_plots(times, traj_by_alpha):
    plot_bloch_sphere(traj_by_alpha)
    plot_spin_components(times, traj_by_alpha)
