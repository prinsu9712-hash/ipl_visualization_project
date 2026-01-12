import pandas as pd
import matplotlib.pyplot as plt
import os

import utils.transport
import utils.session
# 1. Read the CSV file
df = pd.read_csv("ipl.csv")

# Create plots folder if not exists
if not os.path.exists("plots"):
    os.mkdir("plots")

# =============================
# BAR GRAPH: Top 10 Run Scorers
# =============================
top10 = df.sort_values("runs", ascending=False).head(10)

plt.figure(figsize=(10,5))
plt.bar(top10["player"], top10["runs"])
plt.title("Top 10 IPL Run Scorers")
plt.xlabel("Players")
plt.ylabel("Runs Scored")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("plots/top_10_runs.png")
plt.close()

# =============================================
# SCATTER PLOT: Strike Rate vs Runs Comparison
# =============================================
plt.figure(figsize=(8,5))
plt.scatter(df["strike_rate"], df["runs"])
plt.title("Strike Rate vs Runs")
plt.xlabel("Strike Rate")
plt.ylabel("Runs")
plt.tight_layout()
plt.savefig("plots/strike_rate_vs_runs.png")
plt.close()

# =====================================
# PIE CHART: Wicket Type Distribution
# =====================================
wicket_count = df["wicket_type"].value_counts()

plt.figure(figsize=(7,7))
plt.pie(wicket_count, labels=wicket_count.index, autopct="%1.1f%%")
plt.title("Wicket Type Breakdown")
plt.savefig("plots/wicket_pie_chart.png")
plt.close()

print("All graphs created! Check the 'plots' folder.")
