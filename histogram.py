from utils import *
from colours import *
import os 
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Serif'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.linewidth'] = 1
plt.rcParams["figure.autolayout"] = True
cm = 1/2.54  # centimeters in inches

def create_histogram(partition_name: str, run_times: list) -> None:
    plt.figure(figsize=(10*cm, 10*cm))
    plt.hist(run_times, bins=20, alpha=0.5, label='Run Times', color = CB91_Green)
    plt.xlabel('Time (hours)')
    plt.ylabel('Frequency')
    plt.title(f'{partition_name}')
    plt.savefig(f'img/{partition_name}_histogram.png')
    plt.close()

for lines in get_paritions():
    all_csv_files = os.listdir(f'../partitions/{lines}')
    run_times = []
    requested_times = []
    for file in all_csv_files:
        new_run_times, new_requested_times = parse_data(get_data(file))
        run_times.extend(new_run_times)
        requested_times.extend(new_requested_times)

    create_histogram(lines, run_times)
