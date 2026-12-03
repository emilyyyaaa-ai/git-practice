#成绩查询
n = int(input())
a_Dict = {}

for _ in range(n):
    name,score = input().split()
    score = int(score)
    a_Dict[name] = score

q = int(input("请输入查询次数"))


for _ in range(q):
    name_finding = input("请输入要查询的姓名")
    if name_finding in a_Dict:
        print(a_Dict[name_finding])
    else:
        print("NOT FOUND")
