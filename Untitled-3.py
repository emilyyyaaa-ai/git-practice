text = input("请输入文本：")
shift = int(input("请输入移位数："))

result = ""
for c in text:
    if c.isalpha():
        base = ord('A') if c.isupper() else ord('a')
        result += chr((ord(c) - base + shift) % 26 + base)
    else:
        result += c

print("加密结果：", result)