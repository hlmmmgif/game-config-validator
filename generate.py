import sys,csv,json
from llm_client import ask
from economy_check import values_check,file_dir

# 三个 v0.1 简化假设，正式版应从配置或需求中读取
DEFAULT_FEE = 1000
DEFAULT_TIME = 5
TARGET_RATIO = 0.85


def _mark_from_input(data_dict,sources):
    """把已被 ① 段抽取出值的字段标为「需求原文」。"""
    for key, val in data_dict.items():
        if val != "":
            sources[key] = "需求原文"


def generate_config(data_dict,sentence=None):
    sources = dict.fromkeys(data_dict, "未填")

    if data_dict["物品ID"] == "":
        print("物品ID为空，跳过生成", file=sys.stderr)
        _mark_from_input(data_dict, sources)
        return data_dict, sources
    if data_dict["分解产物1_ID"] == "":
        if sentence is not None:
            print(llm(sentence))
        _mark_from_input(data_dict, sources)
        return data_dict, sources

    value = values_check()
    cost = value[data_dict["物品ID"]] + DEFAULT_FEE
    total_produce = TARGET_RATIO * cost

    if data_dict["分解产物2_ID"] == "":
        num1 = int(total_produce / value[data_dict["分解产物1_ID"]])
        num2 = 0
    else:
        num1 = int(total_produce * 5 / 6 / value[data_dict["分解产物1_ID"]])
        num2 = int(total_produce * 1 / 6 / value[data_dict["分解产物2_ID"]])
        sources["分解产物2_ID"] = "需求原文"

    data_dict["产物1数量"] = num1
    data_dict["产物2数量"] = num2
    data_dict["分解手续费"] = DEFAULT_FEE
    data_dict["分解耗时(秒)"] = DEFAULT_TIME

    # 集中在末尾统一标来源，比每次赋值后跟一行更容易看出有没有漏
    sources["物品ID"] = "需求原文"
    sources["分解产物1_ID"] = "需求原文"
    sources["产物1数量"] = "公式计算"
    sources["产物2数量"] = "公式计算"
    sources["分解手续费"] = "常量"
    sources["分解耗时(秒)"] = "常量"

    return data_dict, sources

def select():
    selections = {}
    complete_dir = file_dir("data/物品表.csv")
    with open(complete_dir, mode="r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["类型"] == "产物":
                selections[row["物品ID"]] = row["物品名"]
        return selections

def llm(sentence):
    system = (
        "你是一个游戏数值策划，你会收到来自策划发出的分解某样物品为某个产物的句子\n"
        "这个句子里面可能会存在说把某个物品分解掉，但是没有说分解什么的情况。\n"
        "你的任务就是推断出可能会分解出来的产物\n"
        "要求：\n"
        "1.这句话在描述什么分解行为？如果不明确，按常识它最可能产出什么？只能从推断的来源里挑，不确定就返回空。\n"
        '2.最后只能输出JSON,格式:{"产物":["60001"]}\n'
        "3.推断可能会分解出的产物最多两个\n"
    )
    question = f"这句话是{sentence} " + f"候选产物有{json.dumps(select(),ensure_ascii=False)}"
    return ask(question, system=system)
