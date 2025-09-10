import matplotlib.pyplot as plt
from colours import *

plt.rcParams["font.family"] = "Serif"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.linewidth"] = 1
plt.rcParams["figure.autolayout"] = True

number_of_cores = []
with open("cron.log", "r") as f:
    for line in f:
        if "Currently" in line and "cores" in line:
            number_of_cores.append(int(line.strip().split("cores")[0].split()[1]))


import matplotlib.dates as mdates
from datetime import datetime, timedelta

fig = plt.figure(figsize=(15 * cm, 10 * cm))

# --- Generate corresponding dates ---
num_days = len(number_of_cores)
start_date = datetime.now() - timedelta(days=num_days)
dates = [start_date + timedelta(days=i) for i in range(num_days)]

# --- Plotting ---
plt.plot(dates, number_of_cores, color=CB91_Blue)

plt.xlabel("Month")
plt.ylabel("Total Cores")
plt.ylim(0, 16128 * 1.1)
plt.axhline(y=15120, color="red", linestyle="--")

# --- Format x-axis as months ---
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("img/total_cores_over_time.png", dpi=500)

