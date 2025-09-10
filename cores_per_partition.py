import subprocess
import matplotlib.pyplot as plt
import pandas as pd

cm = 1 / 2.54


def get_partition_data(csv_file_name: str) -> dict:
    df = pd.read_csv(f"../number_of_cores/{csv_file_name}")
    return df.to_dict(orient="dict")


csv_files = subprocess.run(
    ["ls", "-tr", "../number_of_cores"], stdout=subprocess.PIPE, stderr=subprocess.PIPE
).stdout.decode("utf-8")

partitions = {}


for f in csv_files.splitlines():
    data = get_partition_data(f)

    for key, val in get_partition_data(f).items():

        if key in partitions:
            pass
        else:
            partitions[key] = []


for f in csv_files.splitlines():
    data = get_partition_data(f)

    for key, val in get_partition_data(f).items():

        if key in partitions:
            partitions[key].append(val[0])

        else:
            partitions[key].append(0)

import matplotlib.dates as mdates
from datetime import datetime, timedelta

fig = plt.figure(figsize=(18 * cm, 10 * cm))

# Define start date assuming data is oldest-to-newest, one per day
num_days = len(next(iter(partitions.values())))
start_date = datetime.now() - timedelta(days=num_days)
dates = [start_date + timedelta(days=i) for i in range(num_days)]

# Plot each partition
for key, val in partitions.items():
    if key in ["ch4421", "priority", "gpu", "debug", "ineractive", "gpu.A30"]:
        continue
    plt.plot(dates[:len(val)], val, label=key)  # Ensure

# Format x-axis as months
ax = plt.gca()
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))

plt.xlabel("Month")
plt.ylabel("Cores Used")
plt.legend(loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("img/cores_per_partition.png", dpi=500)


fig = plt.figure(figsize=(15 * cm, 15 * cm))
sums = []
labels = []
for key, val in partitions.items():
    if key in ["ch4421", "priority", "gpu", "debug", "ineractive", "gpu.A30"]:
        pass
    else:
        sums.append(sum(val))
        labels.append(key)

other = 0
for i, (s, l) in enumerate(zip(sums, labels)):
    if s < 3000:
        other += s
        sums[i] = "r"
        labels[i] = "r"

sums = [i for i in sums if i != "r"]
labels = [i for i in labels if i != "r"]

sums.append(other)
labels.append("other")

print(sums, labels)
plt.tight_layout()
plt.pie(sums, labels=labels, autopct="%1.1f%%", startangle=90)
plt.axis("equal")  # Ensures pie is a circle
plt.savefig("img/partitions_pie.png")
