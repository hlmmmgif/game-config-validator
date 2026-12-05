import sys

from economy_check import values_check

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
    """补全 7 个字段，返回 (配置字典, 每个字段的来源)。

    来源只有 5 种取值：需求原文 / 公式计算 / 常量 / AI推断 / 未填。
    "未填" 有两种场景：这句话没提这个字段，或输入不全放弃了生成。
    """
    sources = dict.fromkeys(data_dict, "未填")

    if data_dict["物品ID"] == "":
        print("物品ID为空，跳过生成", file=sys.stderr)
        _mark_from_input(data_dict, sources)
        return data_dict, sources
    if data_dict["分解产物1_ID"] == "":
        print("分解产物1_ID为空，跳过生成", file=sys.stderr)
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

