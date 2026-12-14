def caesar_cipher(text, shift):
    """凯撒加密/解密核心函数"""
    result = []
    for char in text:
        if char.isupper():
            result.append(chr((ord(char) - 65 + shift) % 26 + 65))
        elif char.islower():
            result.append(chr((ord(char) - 97 + shift) % 26 + 97))
        else:
            result.append(char)
    return ''.join(result)


def main():
    print("=" * 40)
    print("       🔐 凯撒加密 / 解密工具")
    print("=" * 40)

    while True:
        # 1. 输入文本
        text = input("\n请输入要处理的文本（输入 q 退出）：")
        if text.lower() == 'q':
            print("再见！")
            break

        # 2. 输入移位数
        while True:
            try:
                shift = int(input("请输入移位数（整数，例如 3）："))
                break
            except ValueError:
                print("❌ 请输入一个整数！")

        # 3. 选择模式
        mode = input("请选择模式（e=加密 / d=解密）：").strip().lower()

        # 4. 根据模式执行
        if mode == 'e':
            result = caesar_cipher(text, shift)
            print(f"\n✅ 加密结果 (移位 {shift})：{result}")
        elif mode == 'd':
            result = caesar_cipher(text, -shift)
            print(f"\n✅ 解密结果 (移位 -{shift})：{result}")
        else:
            print("❌ 无效模式，请输入 e 或 d")


if __name__ == "__main__":
    main()