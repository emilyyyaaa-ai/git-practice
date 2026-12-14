s = input()
records = s.split(';')

from collections import OrderedDict
res = OrderedDict()

for rec in records:
    rec = rec.strip()
    if rec == "":
        continue
    
    if rec.count(':') != 1:
        continue
    code_raw, num_raw = rec.split(':', 1)
    code_raw = code_raw.strip()
    num_raw = num_raw.strip()

    
    if len(code_raw) != 4:
        continue
    c1, c2, c3, c4 = code_raw
    if not (c1.isalpha() and c2.isalpha() and c3.isdigit() and c4.isdigit()):
        continue
    code = code_raw.upper()

    
    if not num_raw.isdigit():
        continue
    num = int(num_raw)
    if not (1 <= num <= 20):
        continue

    
    if code in res:
        res[code] += num
    else:
        res[code] = num


for k, v in res.items():
    print(k, v)
