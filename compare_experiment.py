import csv
import os
import numpy as np
import matplotlib.pyplot as plt


def load_two_col(path):
    xs = []
    ys = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if len(row) >= 2 and row[0].strip() != "" and row[1].strip() != "":
                xs.append(float(row[0]))
                ys.append(float(row[1]))
    return np.array(xs), np.array(ys)


def load_three_col(path):
    xs = []
    ys = []
    es = []
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if len(row) >= 3 and row[0].strip() != "":
                xs.append(float(row[0]))
                ys.append(float(row[1]))
                es.append(float(row[2]))
    return np.array(xs), np.array(ys), np.array(es)


def main():
    t_exp, mz_exp = load_two_col("data/Fig1a_experiment.csv")
    t_llg, mz_llg = load_two_col("data/Fig1a_full_LLG.csv")

    b_exp, f_exp, f_err = load_three_col("data/Fig1c_experiment.csv")
    b_lin, f_lin = load_two_col("data/Fig1c_linearized_LLG_before_heat.csv")
    b_full, f_full = load_two_col("data/Fig1c_full_LLG_after_heat.csv")

    f_lin_interp = np.interp(b_exp, b_lin, f_lin)
    f_full_interp = np.interp(b_exp, b_full, f_full)
    mae_lin = float(np.mean(np.abs(f_exp - f_lin_interp)))
    mae_full = float(np.mean(np.abs(f_exp - f_full_interp)))

    mask = (t_exp >= 0.0) & (t_exp <= 0.35)
    t_exp_w = t_exp[mask]
    mz_exp_w = mz_exp[mask]

    os.makedirs("results", exist_ok=True)
    with open("results/experiment_comparison.csv", "w") as f:
        f.write("metric,value\n")
        f.write(f"n_time_points_exp,{len(t_exp)}\n")
        f.write(f"n_field_points_exp,{len(b_exp)}\n")
        f.write(f"mae_linearized_LLG_before_heat_GHz,{mae_lin:.4f}\n")
        f.write(f"mae_full_LLG_after_heat_GHz,{mae_full:.4f}\n")

    os.makedirs("figures", exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.5))

    axes[0].plot(t_exp_w, mz_exp_w, "o", color="#1f77b4", markersize=3.2, alpha=0.75, label="Lab data (TR-MOKE Fe film)")
    axes[0].plot(t_llg, mz_llg, "-", color="#d62728", linewidth=2.0, label="Full LLG theory curve")
    axes[0].set_title("Magnetization Precession: Lab vs LLG Theory")
    axes[0].set_xlabel("Delay time (ns)")
    axes[0].set_ylabel("M_z (arb. units)")
    axes[0].legend(loc="upper right", fontsize=8)
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(b_lin, f_lin, "--", color="#7f7f7f", linewidth=1.8, label=f"Linearized LLG (MAE={mae_lin:.2f} GHz)")
    axes[1].plot(b_full, f_full, "-", color="#d62728", linewidth=2.0, label=f"Full LLG after heat (MAE={mae_full:.2f} GHz)")
    axes[1].errorbar(b_exp, f_exp, yerr=f_err, fmt="o", color="#1f77b4", capsize=3, markersize=5, label="Lab data (Fe(001), error bars)")
    axes[1].set_title("Precession Frequency vs Magnetic Field")
    axes[1].set_ylim(3.5, 11.5)
    axes[1].set_xlabel("Magnetic field (mT)")
    axes[1].set_ylabel("Frequency (GHz)")
    axes[1].legend(loc="upper center", fontsize=7.8)
    axes[1].grid(True, alpha=0.3)

    fig.suptitle("Theory vs Practical Lab Data (Gerevenkov et al., Zenodo 10.5281/zenodo.20414743)", fontsize=11)
    fig.tight_layout()
    fig.savefig("figures/theory_vs_experiment.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    assert len(b_exp) == 8
    assert mae_full < mae_lin
    print(f"comparison passed: linearized MAE = {mae_lin:.3f} GHz | full LLG MAE = {mae_full:.3f} GHz")
    print(f"time points={len(t_exp)}, window points={len(t_exp_w)}")


if __name__ == "__main__":
    main()
