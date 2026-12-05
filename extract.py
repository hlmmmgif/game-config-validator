from check_config import CheckAbort
import os,csv,sys
from llm_client import ask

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

def name_to_id(name):
    names = load_name_to_id()
    if name == "":
        return ""
    else:
        return names[name]

def parse_sentence(sentence):
    names = load_name_to_id()
    positions = {}
    after_decompose = []
    product1 = ""
    product2 = ""
    main_name = ""
    for name in names:
        pos = sentence.find(name)
        if pos != -1:
            positions[name] = pos
    sorted_items = sorted(positions.items(),key=lambda x:x[1])
    decompose_pos = sentence.find("分解")
    header = input_check()
    if decompose_pos == -1:
        print(f"句子 {sentence} 中应包含分解二字",file=sys.stderr)
        return dict.fromkeys(header,"")
    else:
        if not positions:
            print(f"在句子 {sentence} 中没有可以用于分解的物品及分解产物",file=sys.stderr)
            return dict.fromkeys(header,"")
    for item in sorted_items:
        if item[1] < decompose_pos:
            if  main_name == "":
                main_name = item[0]
        else:
            after_decompose.append(item[0])
    if len(after_decompose) == 0:
        print(f"在句子 {sentence} 没有找到分解出的产物",file=sys.stderr)
    if main_name != "":
        if len(after_decompose) == 1:
            product1 = after_decompose[0]
        if len(after_decompose) >= 2:
            product1 = after_decompose[0]
            product2 = after_decompose[1]
    else:
        if len(after_decompose) == 1:
            main_name = after_decompose[0]
            print(f"在句子 {sentence} 中只有被分解的物品，没有分解出的产物",file=sys.stderr)
        elif len(after_decompose) ==2:
            main_name = after_decompose[0]
            product1 = after_decompose[1]
        else:
            main_name = after_decompose[0]
            product1 = after_decompose[1]
            product2 = after_decompose[2]
    product1_id = name_to_id(product1)
    product2_id = name_to_id(product2)
    main_id = name_to_id(main_name)
    final_dict = dict.fromkeys(header,"")
    final_dict["物品ID"] = main_id
    final_dict["分解产物1_ID"] = product1_id
    final_dict["分解产物2_ID"] = product2_id
    return final_dict
     

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        sentence = " ".join(args)
        print(parse_sentence(sentence))
    else:
        print("用法：python extract.py <文件名>")
        sys.exit(2)
