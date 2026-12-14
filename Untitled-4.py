def jiami(text,shift):
    result = ""
    for ch in text:
        if 'a' <= ch <= 'z':
            new = chr((ord(ch) - ord('a') + shift)) % 26 + ord('a')
            result += new
        elif 'A' <= ch <= 'Z':
            new