# ZhuyinSort
# 有鑑於每次在更新zhuyin fixer的詞彙時，
# 花費相當多的時間在把詞彙根據注音排序放入字典中，
# 因此想寫這個程式幫助縮短花費排序的時間。

import json

# 排序表
SortOrder = ["-", "ˊ", "ˇ", "ˋ", "˙", "ㄅ", "ㄆ", "ㄇ", "ㄈ", "ㄉ", "ㄊ", "ㄋ", "ㄌ", 
             "ㄍ", "ㄎ", "ㄏ", "ㄐ", "ㄑ", "ㄒ", "ㄓ", "ㄔ", "ㄕ", "ㄖ", 
             "ㄗ", "ㄘ", "ㄙ", "ㄧ", "ㄨ", "ㄩ", "ㄚ", "ㄛ", "ㄜ", "ㄝ", 
             "ㄞ", "ㄟ", "ㄠ", "ㄡ", "ㄢ", "ㄣ", "ㄤ", "ㄥ", "ㄦ"]

OrderMap = {char: i for i, char in enumerate(SortOrder)}


def ReadJson(FilePath):
    """讀取辭典原始資料"""
    with open(FilePath, "r", encoding="utf-8") as f:
        return json.load(f)

def CustomKey(word):
    """定義排序規則"""
    return [OrderMap.get(char, len(SortOrder)) for char in word]

def WriteJson(NewList):
    """輸出排序後的辭典"""
    with open("NewDict.json", "w", encoding="utf-8") as f:
        json.dump(NewList, f, ensure_ascii=False)


if __name__ == "__main__":
    OriFile = "OriDict.json"
    OriDict = ReadJson(OriFile)
    SortedKeys = sorted(OriDict, key=CustomKey)
    NewDict = {k: OriDict[k] for k in SortedKeys}
    WriteJson(NewDict)
    print("已完成字典排序，並輸出至NewDict.json")
