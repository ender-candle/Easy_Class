import numpy
import pyautogui
from paddleocr import PaddleOCR
import paddle
import json
import re

path = r"mental health/answer1.json"

file = open(path, "r", encoding="utf-8")
dic = json.load(file)
file.close()

paddle.set_device('gpu')
ocr = PaddleOCR()

def get_key(sign):
    for p1 in range(len(result)):
        if sign in result[p1]:  # 定位 ]
            if result[p1].index(sign) == len(result[p1]) - 1:  # ] 位于末尾，题目位于下一字符串
                for p2 in range(len(result)):
                    if "A." in result[p2]:  # 定位 A.
                        return "".join(result[p1 + 1:p2])
                    if "正确答案" in result[p2]:  # 定位 正确答案
                        return "".join(result[p1 + 1:p2])
            else:  # ] 不位于末尾，紧跟题目
                for p2 in range(len(result)):
                    if "A." in result[p2]:  # 定位 A.
                        s = result[p1:p2]
                        s[0] = s[0].split(sign, 1)[1]
                        return "".join(s)
                    if "正确答案" in result[p2]:  #定位 正确答案
                        s = result[p1:p2]
                        s[0] = s[0].split(sign, 1)[1]
                        return "".join(s)
    return ""

for i in range(25):
    key = ""
    value = [0]
    image = pyautogui.screenshot(region=(312, 167, 656, 1426))
    # image.save(r"C:\Users\ender_candle\Desktop\test1.png")
    image = numpy.array(image)
    result = ocr.predict(image)[0]['rec_texts']
    # print(result)

    if "正确答案" in result[0]: # 某些情况下需要反转
        result.reverse()
    key = get_key("]")
    if key == "":
        key = get_key("〕")
        if key == "":
            print(f"第{i + 1}题 题目获取失败 {result}")
            pyautogui.click(x=887, y=1542)
            continue
        else:
            print("*", end='')
    for j in range(len(result)):
        if "正确答案" in result[j]:
            if len(result[j].split("：", 1)[1]) == 1: # 单选
                value[0] = 1
                letter = result[j].split("：", 1)[1]
                result[j] = ""
                for k in range(len(result)):
                    if letter + "." in result[k]:
                        value.append(result[k].split(".", 1)[1])
                        break
            elif bool(re.search("[A-Z]", result[j].split("：", 1)[1])): # 多选
                value[0] = int((len(result[j].split("：", 1)[1]) + 1) / 2)
                option = result[j].split("：", 1)[1].split("、")
                result[j] = ""
                for letter in option:
                    for k in range(len(result)):
                        if letter + "." in result[k]:
                            value.append(result[k].split(".", 1)[1])
                            break
            else:
                value[0] = -1
                value.append(result[j].split("：", 1)[1])
                break
    if value[0] == 0:
        print(f"第{i + 1}题 答案获取失败")
    dic[key] = value
    pyautogui.click(x=887, y=1542)
    print(f"第{i + 1}题  {key}  {value}")

file = open(path, "w", encoding="utf-8")
json.dump(dic, file, ensure_ascii=False, indent=4)
file.close()
print()
print(len(dic))
pyautogui.click(x=354, y=206)
