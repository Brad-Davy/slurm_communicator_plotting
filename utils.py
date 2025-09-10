import os 
import pandas as pd


def get_paritions():
    partitions = os.listdir('../partitions')
    return partitions


def get_data(file_name: str ) -> dict:
    parition = file_name.split('_')[0]
    data = pd.read_csv(f'../partitions/{parition}/{file_name}')
    data = data.to_dict(orient='records')
    return data

def parse_data(data_dict: dict) -> tuple[list, list]:
    
    run_time = []
    requested_time = []

    for lines in data_dict:
        run_time.append(convert_string_to_number_of_hours(lines['run_times']))
        requested_time.append(convert_string_to_number_of_hours(lines['requested_times']))

    return (run_time, requested_time)

def convert_minuets_in_to_time_string(minutes: int) -> str:
    try:
        if int(minutes // 60) < 24:
            hours = int(minutes // 60)
            minutes = int(minutes % 60)
            return f'{hours}:{minutes}'
        else:
            days = int(minutes // 1440)
            hours = int((minutes % 1440) // 60)
            minutes = int((minutes % 1440) % 60)
            return f'{days}-{hours}:{minutes}'
    except:
        print(minutes)
        return '0:0'

def convert_string_to_number_of_hours(time_string: str) -> int:
    '''
    This function takes a string in the format of 'D-HH:MM:SS' or 'HH:MM:SS' and converts it to the total number of minutes.
    The if stsatement checks if the string contains a '-' which indicates that the job has been running for more than 24 hours.
    The if statements also deal with edge cases where the string isnt as anticipated. Could be more elegant.
    '''

    split_time = time_string.split(':')

    if '-' in split_time[0]:
        days = int(split_time[0].split('-')[0])
        hours = int(split_time[0].split('-')[1])
        minutes = int(split_time[1])
        if split_time[2] == '+':
            seconds = 0
        else:
            seconds = int(split_time[2])
        return ((days * 24 * 60) + (hours * 60) + minutes + (seconds /60) )/60
    else:
        try:
            hours = int(split_time[0])
            minutes = int(split_time[1])
            seconds = int(split_time[2])
            return ((hours * 60) + minutes + (seconds /60) ) / 60
        except:
            return 0
