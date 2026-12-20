import math
import os
import numpy as np


def llg_derivative(m, b, alpha):
    cross1 = np.cross(m, b)
    cross2 = np.cross(m, cross1)
    factor = -1.0 / (1.0 + alpha * alpha)
    return factor * (cross1 + alpha * cross2)


def rk4_step(m, b, alpha, dt):
    k1 = llg_derivative(m, b, alpha)
    k2 = llg_derivative(m + 0.5 * dt * k1, b, alpha)
    k3 = llg_derivative(m + 0.5 * dt * k2, b, alpha)
    k4 = llg_derivative(m + dt * k3, b, alpha)
    m_next = m + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return m_next / np.linalg.norm(m_next)


def simulate_spin(m0, b, alpha, t_max, dt):
    n_steps = int(t_max / dt)
    times = np.zeros(n_steps + 1)
    traj = np.zeros((n_steps + 1, 3))

    m = np.array(m0, dtype=float)
    m = m / np.linalg.norm(m)
    b_vec = np.array(b, dtype=float)
    traj[0] = m

    for i in range(n_steps):
        m = rk4_step(m, b_vec, alpha, dt)
        times[i + 1] = (i + 1) * dt
        traj[i + 1] = m

    return times, traj


def save_results(times, traj_by_alpha):
    os.makedirs("results", exist_ok=True)

    with open("results/llg_summary.csv", "w") as f:
        f.write("alpha,initial_mz,mz_at_t8,final_mz,max_norm_error\n")
        idx_t8 = int(round(8.0 / (times[1] - times[0])))
        for alpha in traj_by_alpha:
            traj = traj_by_alpha[alpha]
            norms = np.linalg.norm(traj, axis=1)
            norm_err = float(np.max(np.abs(norms - 1.0)))
            f.write(f"{alpha:.2f},{traj[0, 2]:.6f},{traj[idx_t8, 2]:.6f},{traj[-1, 2]:.6f},{norm_err:.2e}\n")

    mid_traj = traj_by_alpha[0.1]
    with open("results/trajectory_alpha_0.1.csv", "w") as f:
        f.write("t,mx,my,mz\n")
        for i in range(0, len(times), 5):
            f.write(f"{times[i]:.3f},{mid_traj[i, 0]:.6f},{mid_traj[i, 1]:.6f},{mid_traj[i, 2]:.6f}\n")


def check_physics():
    theta = math.radians(70.0)
    m0 = [math.sin(theta), 0.0, math.cos(theta)]
    b = [0.0, 0.0, 1.0]
    dt = 0.02

    times0, t0 = simulate_spin(m0, b, 0.0, 25.0, dt)
    _, t1 = simulate_spin(m0, b, 0.1, 25.0, dt)
    _, t3 = simulate_spin(m0, b, 0.3, 25.0, dt)

    max_err = max(
        float(np.max(np.abs(np.linalg.norm(t0, axis=1) - 1.0))),
        float(np.max(np.abs(np.linalg.norm(t1, axis=1) - 1.0))),
        float(np.max(np.abs(np.linalg.norm(t3, axis=1) - 1.0))),
    )
    mz_drift = float(np.max(np.abs(t0[:, 2] - m0[2])))
    idx_period = int(round(2.0 * math.pi / dt))
    idx_t8 = int(round(8.0 / dt))
    period_err = float(np.linalg.norm(t0[idx_period] - np.array(m0)))

    assert max_err < 1e-10
    assert mz_drift < 1e-6
    assert period_err < 1e-2
    assert t3[-1, 2] > 0.999
    assert t3[idx_t8, 2] > t1[idx_t8, 2] > t0[idx_t8, 2]

    print(
        f"check passed: norm_err={max_err:.2e}, mz_drift(a=0)={mz_drift:.2e}, "
        f"period_err={period_err:.4f}, mz_final(a=0.1)={t1[-1, 2]:.4f}, mz_final(a=0.3)={t3[-1, 2]:.4f}"
    )


def main():
    from plots import make_all_plots

    check_physics()

    theta = math.radians(70.0)
    m0 = [math.sin(theta), 0.0, math.cos(theta)]
    b = [0.0, 0.0, 1.0]
    alphas = [0.0, 0.1, 0.3]
    t_max = 25.0
    dt = 0.02

    traj_by_alpha = {}
    times = None
    for alpha in alphas:
        times, traj = simulate_spin(m0, b, alpha, t_max, dt)
        traj_by_alpha[alpha] = traj

    save_results(times, traj_by_alpha)
    make_all_plots(times, traj_by_alpha)

    idx_t8 = int(round(8.0 / dt))
    for alpha in alphas:
        traj = traj_by_alpha[alpha]
        print(f"alpha={alpha:.1f}: mz(0)={traj[0, 2]:.4f}, mz(8)={traj[idx_t8, 2]:.4f}, mz(25)={traj[-1, 2]:.4f}")


if __name__ == "__main__":
    main()
