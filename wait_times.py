import pandas as pd
import os
from colours import *
import matplotlib.pyplot as plt
import numpy as np
import subprocess

plt.rcParams['font.family'] = 'Serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.linewidth'] = 1
plt.rcParams["figure.autolayout"] = True
cm = 1/2.54
files = subprocess.run(["ls", "-tr", "../wait_times"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE).stdout.decode("utf-8").splitlines()



def get_wait_times(file_name: str):
    df = pd.read_csv(f"../wait_times/{file_name}")
    partitions = []
    wait_times = []
    for key, value in df.to_dict().items():
        partitions.append(key)
        wait_times.append(value[0])
    return dict(zip(partitions, wait_times))

main_wait_time = {}
for file in files:
    for partitions, wait_times in get_wait_times(file).items():
        if partitions in main_wait_time:
            main_wait_time[partitions].append(wait_times)
        else:
            main_wait_time[partitions] = [wait_times]

import matplotlib.dates as mdates
from datetime import datetime, timedelta

fig = plt.figure(figsize=(15*cm, 10*cm))
max_wait_time_length = []
start_date = datetime.now()

for p_name, wait_times in main_wait_time.items():
    if p_name in ['priority', 'ch4421', 'debug', 'interactive', 'A100-urgent']:
        continue
    moving_avg = np.convolve(wait_times, np.ones(5)/5, mode='valid')
    max_wait_time_length.append(len(moving_avg))

    # Create list of actual dates for x-axis
    days_back = len(moving_avg)
    dates = [start_date - timedelta(days=i) for i in range(days_back)][::-1]

    plt.plot(dates, moving_avg, label=p_name)

# Format x-axis with months
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))

plt.xlabel('Month')
plt.ylabel('Wait Time / Minutes')
plt.legend(loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('img/wait_times.png', dpi=500)

