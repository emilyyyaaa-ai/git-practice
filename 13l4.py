
def get_total(g1, g2, g3):
    return g1 + g2 + g3

n = int(input())
a_Dict = {}
valid_list = [] 
excellent = 0
pass_num = 0
low = 0

for _ in range(n):
    parts = input().split()
    name = parts[0]
    g1 = int(parts[1])
    g2 = int(parts[2])
    g3 = int(parts[3])
    a_Dict[name] = (g1, g2, g3)

    if g1 == -1 or g2 == -1 or g3 == -1:
        continue

    total = get_total(g1, g2, g3)
    valid_list.append((name, total))

    if total >= 270:
        excellent += 1
    elif total >= 180:
        pass_num += 1
    else:
        low += 1

count_valid = len(valid_list)
print(count_valid)
if count_valid == 0:
    avg = 0.00
else:
    sum_all = sum(item[1] for item in valid_list)
    avg = sum_all / count_valid
print(f"{avg:.2f}")

if count_valid == 0:
    print("NONE")
else:
    max_total = -1
    max_name = ""
    for name, t in valid_list:
        if t > max_total:
            max_total = t
            max_name = name
    print(f"{max_name} {max_total}")
print(excellent, pass_num, low)
