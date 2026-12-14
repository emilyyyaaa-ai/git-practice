def caesar_cipher(text, shift):
    """
    凯撒加密/解密函数
    text:  要处理的文本
    shift: 移位数（正数加密，负数解密）
    """
    result = []
    for char in text:
        if char.isupper():
            # 大写字母 A-Z (65-90)
            new_char = chr((ord(char) - 65 + shift) % 26 + 65)
            result.append(new_char)
        elif char.islower():
            # 小写字母 a-z (97-122)
            new_char = chr((ord(char) - 97 + shift) % 26 + 97)
            result.append(new_char)
        else:
            # 非字母字符保持不变
            result.append(char)
    return ''.join(result)


# ===== 使用示例 =====
if __name__ == "__main__":
    original = "Hello, World!"
    shift = 3

    # 加密
    encrypted = caesar_cipher(original, shift)
    print(f"原文: {original}")
    print(f"加密 (shift={shift}): {encrypted}")

    # 解密（用负的 shift）
    decrypted = caesar_cipher(encrypted, -shift)
    print(f"解密 (shift=-{shift}): {decrypted}")