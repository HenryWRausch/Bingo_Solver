"""Calculate statistics and graphics for the correlation between number of players in the game and turns to win"""

# pyright: basic

from collections import defaultdict
from statistics import mean, median, quantiles, stdev

import matplotlib.pyplot as plt
import pandas as pd

from engine import BingoEngine, FiveAnyWay

TRIAL_COUNT = 10_000
player_counts = list(range(1, 501, 5))

results: dict[int, defaultdict[int, int]] = {c: defaultdict(int) for c in player_counts}

for player_count in player_counts:
    print(f"Starting trials for {player_count} players")
    engine = BingoEngine(player_count, FiveAnyWay())
    for trial in range(TRIAL_COUNT):
        turn_count, _ = engine.sim_game()
        results[player_count][turn_count] += 1

        if trial % 100 == 0:
            print(f"Complete {trial + 1:03} trials")

summary: dict[int, dict[str, int | float]] = {}
for player_count, counts in results.items():
    turns = [t for t, n in counts.items() for _ in range(n)]
    q1, _, q3 = quantiles(turns, n=4)

    summary[player_count] = {
        "n": len(turns),
        "mean": mean(turns),
        "median": median(turns),
        "stdev": stdev(turns),
        "min": min(turns),
        "q1": q1,
        "q3": q3,
        "max": max(turns),
    }

summary_df = pd.DataFrame.from_dict(summary, orient="index")

summary_df.to_csv("../results/turns_to_win_stats.csv")

# Median with interquartile range
fig, ax = plt.subplots()
ax.plot(summary_df.index, summary_df["median"], marker="o", label="Median")
ax.fill_between(
    summary_df.index,
    summary_df["q1"],  # type: ignore
    summary_df["q3"],  # type: ignore
    alpha=0.25,
    label="Q1 to Q3",
)
ax.set_xlabel("Number of players")
ax.set_ylabel("Turns to win")
ax.set_title("Turns to win by player count")
ax.legend()
fig.savefig("../results/turns_to_win.png", dpi=150)
