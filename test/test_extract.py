from extract import parse_sentence
def test_csv():
    assert parse_sentence("把精铁矿石分解成精铁锭和秘银锭") == {"物品ID":'50001',"分解产物1_ID":'60001',
    "产物1数量":"","分解产物2_ID":'60002',"产物2数量":"","分解手续费":"","分解耗时(秒)":"",}
