from check_config import CheckAbort
import os
import csv
import sys

def input_check(path="data/sheet2.csv"):
    try:
        if os.path.getsize(path) == 0:
            raise CheckAbort("文件为空",2)
        with open(path, mode="r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            header = reader.fieldnames
    except FileNotFoundError as e:
            raise CheckAbort(f"{os.path.basename(e.filename)}文件不存在",2) from e 
    return header


def load_name_to_id(path="data/物品表.csv"):
    name_ID = {}
    try:
        if os.path.getsize(path) == 0:
            raise CheckAbort("文件为空",2)
        with open(path, mode="r", encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name_ID[row["物品名"]] = row["物品ID"]
    except FileNotFoundError as e:
        raise CheckAbort(f"{os.path.basename(e.filename)}文件不存在",2) from e 
    return name_ID

def parse_sentence(sentence):
    names = load_name_to_id()
    positons = {}
    for name in names:
        pos = sentence.find(name)
        if pos != -1:
            positons[name] = pos
    return positons
     

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        sentence = " ".join(args)
        print(parse_sentence(sentence))
    else:
        print("用法：python extract.py <文件名>")
        sys.exit(2)
