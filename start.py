import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("ipl_score.csv")




df.insert(1,"age",[25,32,45,21,41,31,32,29])
df.loc[1,"age"] = 30


df["Balls"].replace(0,np.nan , inplace = True)
avg_balls = df["Balls"].mean()
df["Balls"].fillna(avg_balls,inplace = True)
df["strike_rate"] = (df["Runs"]/df["Balls"])*100
print("cleaned data")
print(df)

avg_runs = df["Runs"].mean()

print("avg_run :",avg_runs)

avg_strikerate = np.mean(df["strike_rate"])
print("avgstrile",avg_strikerate)

Team_avg = df.groupby("Team")["Runs"].mean()
print(Team_avg)

above_avg_player = df["Player"][df["Runs"] > avg_runs]
print(above_avg_player)

# Plot Runs
plt.bar(df["Player"], df["Runs"])
plt.title("Runs by IPL Players")
plt.xlabel("Player")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.show()

# Plot Team Average Runs
Team_avg.plot(kind="bar")
plt.title("Average Runs by Team")
plt.xlabel("Team")
plt.ylabel("Average Runs")
plt.show()