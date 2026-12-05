import csv,os
from economy_check import file_dir
from extract import input_check
from check_config import CheckAbort

def save_row(data_dict,path):
    complete_dir = file_dir(path)
    with open(complete_dir,mode="a",encoding="utf-8-sig",newline="") as f:
        writer = csv.DictWriter(f,fieldnames=input_check())
        if os.path.getsize(complete_dir) == 0:
            writer.writeheader()
        writer.writerow(data_dict)
