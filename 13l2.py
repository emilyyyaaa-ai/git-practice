#水果销量份数
a_Dict = {}

fruits = input().split()


for i in fruits:
    
    a_Dict[i] = a_Dict.get(i,0) + 1


for name in sorted(a_Dict):
    print(name,a_Dict[name])
