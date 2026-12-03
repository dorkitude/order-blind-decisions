#!/usr/bin/env python3
"""Figure 1 panels (a)-(c), one file per shape. Numbers from results/pairwise-slots.md."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
slots = [1, 2, 3, 4]
panels = [
 ("a", "(a) First-slot preference", {"OpenAI Decisions": [83.1, 75.8, 78.8, 75.9], "SubQ Snap": [83.9, 77.1, 76.5, 77.1]}),
 ("b", "(b) Decline toward later slots", {"Rune": [74.1, 70.4, 67.9, 67.1], "Microsoft-Decision-1": [72.1, 74.0, 67.9, 66.3]}),
 ("c", "(c) Zigzag favoring slot 2", {"Jev 1.13": [81.0, 83.5, 78.0, 81.1], "Clef-flash": [60.6, 65.0, 60.2, 64.9], "Jev 1.14": [80.5, 83.3, 80.6, 81.6]}),
]
styles = {"OpenAI Decisions": ("#1f5fa8", "-", "o"), "SubQ Snap": ("#6b9bd1", "--", "s"),
          "Rune": ("#b5552a", "-", "o"), "Microsoft-Decision-1": ("#e08a5b", "--", "s"),
          "Jev 1.13": ("#2e7d32", "-", "o"), "Clef-flash": ("#7cb87f", "--", "s"), "Jev 1.14": ("#2e7d32", ":", "^")}
plt.rcParams.update({"font.size": 8, "font.family": "serif", "axes.linewidth": 0.6})
for key, title, models in panels:
    fig = plt.figure(figsize=(3.45, 1.55))
    ax = fig.add_axes([0.13, 0.25, 0.50, 0.62])  # identical plot area in every panel
    for name, ys in models.items():
        c, ls, mk = styles[name]; base = sum(ys) / 4
        ax.plot(slots, [y - base for y in ys], color=c, ls=ls, marker=mk, ms=3.5, lw=1.2, label=name)
    ax.axhline(0, color="#999", lw=0.5); ax.axhspan(-3, 3, color="#eee", lw=0, zorder=0)
    ax.set_title(title, fontsize=8, pad=3)
    ax.set_xticks(slots); ax.set_yticks([-5, 0, 5]); ax.set_ylim(-6.5, 6.5); ax.set_xlim(0.8, 4.2)
    ax.set_xlabel("slot of the correct response", fontsize=7); ax.set_ylabel("pp from model mean", fontsize=7)
    ax.legend(fontsize=6.5, frameon=False, loc="center left", bbox_to_anchor=(1.0, 0.5), handlelength=2)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    fig.savefig(f"fig_shape_{key}.pdf"); fig.savefig(f"fig_shape_{key}.png", dpi=200)
