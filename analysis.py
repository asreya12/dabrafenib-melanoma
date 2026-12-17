"""Compare dabrafenib response across two hotspot groups in 45 melanoma cell lines."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent


def load_data(folder):
    """Check the prepared tables and match by model ID, even when names differ."""
    response = pd.read_csv(folder / "response.csv")
    mutations = pd.read_csv(folder / "mutations.csv")
    for table in (response, mutations):
        if table.isna().any().any():
            raise ValueError("Both input tables must have complete records.")
    if not response["drug"].eq("Dabrafenib").all():
        raise ValueError("Expected one dabrafenib screen.")
    if not response["auc"].between(0, 1).all():
        raise ValueError("AUC must fall between zero and one in this screen.")
    if set(mutations["group"]) != {"BRAF", "NRAS"}:
        raise ValueError("Expected BRAF and NRAS hotspot groups.")

    # The outer join lets us see records missing from either side.
    data = response.merge(mutations, on="model_id", how="outer",
                          validate="one_to_one", indicator=True)
    if not data["_merge"].eq("both").all():
        raise ValueError("Check for IDs that occur in just one file.")
    return data.drop(columns="_merge")


def summarize(data):
    """Compare groups within one screen. Retain full precision for subtraction."""
    summary = data.groupby("group")["auc"].agg(["count", "median", "min", "max"])
    gap = summary.loc["NRAS", "median"] - summary.loc["BRAF", "median"]
    return summary, gap


def plot_response(data, summary, filename):
    """One dot per cell line. Offset nearby dots vertically to reduce overlap."""
    fig, ax = plt.subplots(figsize=(9.5, 4.1))
    fig.subplots_adjust(left=0.15, right=0.86, bottom=0.24, top=0.72)
    fig.text(0.045, 0.885, "Dabrafenib response in melanoma cell lines",
             size=18, weight="bold", color="#142c42")
    fig.text(0.045, 0.8, "Each dot represents one cell line. The vertical bars mark group medians.",
             size=11, color="#43596b")
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.52, 1.52)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1])
    ax.grid(axis="x", color="#dfe6ed", linewidth=0.9)
    ax.set_axisbelow(True)
    ax.axhline(0.5, color="#e3e9ee", lw=1)
    labels = []
    for group, center, color in [("BRAF", 1, "#2264a5"), ("NRAS", 0, "#b24a27")]:
        values = data.loc[data["group"] == group, "auc"].sort_values().tolist()
        # Offset only the vertical positions. The horizontal coordinate is the AUC.
        offsets = []
        for i, value in enumerate(values):
            used = {offsets[j] for j in range(i) if value - values[j] < 0.021}
            level = next(k for k in [0, 1, -1, 2, -2, 3, -3, 4, -4] if k not in used)
            offsets.append(level)
        ax.scatter(values, [center + 0.135 * k for k in offsets], s=64,
                   color=color, edgecolor="white", linewidth=0.7, zorder=3)
        middle = summary.loc[group, "median"]
        ax.vlines(middle, center - 0.39, center + 0.39, color="#142c42", lw=2, zorder=2)
        ax.text(1.065, center, f"{middle:.3f}", color=color, weight="bold",
                size=14, va="center")
        labels.append(f"{group}\nn = {len(values)}")
    ax.set_yticks([1, 0], labels)
    ax.tick_params(length=0, colors="#263c50", labelsize=11, pad=8)
    ax.set_xlabel("Viability AUC    ·    Lower values indicate greater sensitivity",
                  color="#344d61", fontsize=11, labelpad=12)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.savefig(filename, dpi=180, facecolor="white")
    plt.close(fig)


def main():
    data = load_data(ROOT)
    summary, gap = summarize(data)
    print(summary.to_string())
    print(f"Median gap (NRAS minus BRAF) = {gap:.3f} AUC units")

    # Use exact name matching as a diagnostic, never to define the main result.
    by_name = data[data["cell_line"] == data["depmap_name"]]
    _, name_gap = summarize(by_name)
    print(f"Matching names alone retains {len(by_name)} of {len(data)} lines.")
    print(f"Name-based median gap = {name_gap:.3f}")
    summary.to_csv(ROOT / "summary.csv", float_format="%.7f")
    plot_response(data, summary, ROOT / "response.png")


if __name__ == "__main__":
    main()
