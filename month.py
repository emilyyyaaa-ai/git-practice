# month.py
months = "JanFebMarAprMayJUNJULAugSepOctNOvDec"
n = input()
pos = (int(n) - 1) * 3
monthAbbrev = months [pos:pos + 3]
print(monthAbbrev)