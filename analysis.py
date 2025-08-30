import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Data
matches = pd.read_csv("data/matches.csv")
players = pd.read_csv("data/players.csv")

print("\n📊 First 5 Matches:\n", matches.head())
print("\n👤 First 5 Player Records:\n", players.head())

# --- TEAM ANALYSIS ---
winners = matches["result"].apply(lambda x: x.split(" won")[0] if "won" in x else None)
winner_counts = winners.value_counts()

plt.figure(figsize=(7,7))
winner_counts.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("T20 World Cup Winning Distribution")
plt.show()

# --- PLAYER ANALYSIS (Batting) ---
batting = players[players.columns[:7]].dropna()  # batting table subset
if "R" in batting.columns and "Player" in batting.columns:
    top_scorers = batting.groupby("Player")["R"].apply(lambda x: pd.to_numeric(x, errors="coerce").sum()).sort_values(ascending=False).head(10)
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_scorers.values, y=top_scorers.index, palette="viridis")
    plt.title("🏏 Top Run Scorers (Sample)")
    plt.xlabel("Runs")
    plt.show()

# --- PLAYER ANALYSIS (Bowling) ---
if "W" in players.columns and "Player" in players.columns:
    top_bowlers = players.groupby("Player")["W"].apply(lambda x: pd.to_numeric(x, errors="coerce").sum()).sort_values(ascending=False).head(10)
    plt.figure(figsize=(10,5))
    sns.barplot(x=top_bowlers.values, y=top_bowlers.index, palette="magma")
    plt.title("🎯 Top Wicket Takers (Sample)")
    plt.xlabel("Wickets")
    plt.show()

print("✅ Analysis completed. Charts generated.")
