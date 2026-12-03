DEFAULT_FEE = 1000
DEFAULT_TIME = 5
import economy_check

def generate_config(data_dict):
    value = economy_check.values_check()
    input = data_dict["物品ID"] + 1000
    total_produce = 0.85 * input
    if data_dict["分解产物2_ID"] == "":
        num1 = int(total_produce / value["分解产物1_ID"])
    else:
        num1 = int(total_produce *5/6 / value["分解产物1_ID"])
        num2 = int(total_produce *1/6 / value["分解产物2_ID"])

