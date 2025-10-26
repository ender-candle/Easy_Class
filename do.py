import numpy
import pyautogui
from paddleocr import PaddleOCR
import paddle
import json

path = r"mental health/answer1.json"

file = open(path, "r", encoding="utf-8")
dic = json.load(file)
file.close()
keys = dic.keys()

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

while True:
    input("就绪...")
    image = pyautogui.screenshot(region=(312, 167, 656, 1426))
    # image.save(r"C:\Users\ender_candle\Desktop\test1.png")
    image = numpy.array(image)
    result = ocr.predict(image)[0]['rec_texts']
    # print(result)
    # print(result['rec_scores'])
    key = get_key("]")
    if key == "":
        key = get_key("〕")
        if key == "":
            print(f"题目获取失败 {result}")
            continue
        else:
            print("*", end='')
    if key in keys:
        print(dic[key])
    else:
        for i in keys:
            if key[:7] in i:
                print(f"相似题目 {i}  {dic[i]}")
