"""
Part 5 - The four everyday chart types, using the object-oriented
matplotlib style:  fig, ax = plt.subplots()

Every chart is SAVED to a PNG file. If you also want a window to pop up,
uncomment plt.show() at the bottom (needs a desktop session; on Colab
or in a VS Code notebook the chart appears inline instead).

Run (from this folder):   python charts_demo.py
"""
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent

df = pd.read_csv(SCRIPT_DIR / "gradebook.csv").drop_duplicates()
df["average"] = df[["exam1", "exam2", "project"]].mean(axis=1)

NAVY, CYAN = "#1F4E79", "#00A3E0"

# 1. LINE chart: a value changing over an ordered axis (time, steps, ...)
weeks = [1, 2, 3, 4, 5, 6]
avg_quiz = [71, 74, 73, 79, 82, 85]
fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(weeks, avg_quiz, marker="o", color=NAVY)
ax.set_xlabel("Quiz number")
ax.set_ylabel("Class average")
ax.set_title("Class Average Across Quizzes")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(SCRIPT_DIR / "1_line.png", dpi=120)
plt.close(fig)

# 2. BAR chart: compare one number across categories
by_major = df.groupby("major")["average"].mean().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(by_major.index, by_major.values, color=NAVY)
ax.set_ylabel("Average score")
ax.set_title("Average Score by Major")
for i, v in enumerate(by_major.values):            # label each bar
    ax.text(i, v + 1, f"{v:.1f}", ha="center")
ax.set_ylim(0, 100)
fig.tight_layout()
fig.savefig(SCRIPT_DIR / "2_bar.png", dpi=120)
plt.close(fig)

# 3. HISTOGRAM: the distribution (shape) of one numeric column
fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(df["exam1"], bins=[50, 60, 70, 80, 90, 100], color=CYAN, edgecolor="white")
ax.set_xlabel("Exam 1 score")
ax.set_ylabel("Number of students")
ax.set_yticks(range(0, 4))                         # whole-number ticks: you cannot have 2.5 students
ax.set_title("Exam 1 Score Distribution")
fig.tight_layout()
fig.savefig(SCRIPT_DIR / "3_hist.png", dpi=120)
plt.close(fig)

# 4. SCATTER plot: the relationship between two numeric columns
fig, ax = plt.subplots(figsize=(6, 4))
ax.scatter(df["attendance"] * 100, df["average"], color=NAVY)
for _, row in df.iterrows():
    ax.annotate(row["student"], (row["attendance"] * 100, row["average"]),
                textcoords="offset points", xytext=(4, 4), fontsize=8)
ax.set_xlabel("Attendance (%)")
ax.set_ylabel("Average score")
ax.set_title("Attendance vs. Average Score")
fig.tight_layout()
fig.savefig(SCRIPT_DIR / "4_scatter.png", dpi=120)
plt.close(fig)

# 5. Several charts in ONE figure: a grid of Axes
fig, axes = plt.subplots(1, 2, figsize=(10, 4))     # 1 row, 2 columns
axes[0].bar(by_major.index, by_major.values, color=NAVY)
axes[0].set_title("Average by Major")
axes[1].hist(df["exam1"], bins=5, color=CYAN, edgecolor="white")
axes[1].set_title("Exam 1 Distribution")
fig.suptitle("Gradebook Overview")
fig.tight_layout()
fig.savefig(SCRIPT_DIR / "5_two_panels.png", dpi=120)
plt.close(fig)

# 6. The pandas shortcut: Series/DataFrame .plot() calls matplotlib for you
ax = by_major.plot(kind="barh", color=CYAN, title="Average by Major (pandas .plot)")
ax.set_xlabel("Average score")
ax.figure.tight_layout()
ax.figure.savefig(SCRIPT_DIR / "6_pandas_plot.png", dpi=120)
plt.close(ax.figure)

print("Backend in use:", matplotlib.get_backend())
print("Saved: 1_line.png 2_bar.png 3_hist.png 4_scatter.png 5_two_panels.png 6_pandas_plot.png")
# plt.show()
