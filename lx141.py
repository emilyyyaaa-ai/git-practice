s = input()
biaodian = ".,!?;:"
for ch in biaodian:
    words = biaodian.replace(ch,"")
words = words .lower()
words1 = words.split()
alist = ''.join(words1)
number_total = len(alist)
number_unique = len(set(alist))
print(number_total,number_unique)
long_word = words[0]
for i in alist:
    if len(i) > len(long_word):
        long_word = i
    print(i) 