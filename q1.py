def fee(x,t,p,q):
    if x <= t:
        return x * p
    else:
        return t * p + (x - t) * q

data = list(map(int,input().split()))
n = data[0]
t1, p1, q1 = data[1], data[2], data[3]
t2, p2, q2 = data[4], data[5], data[6]


total = 0
cnt2 = 0




for i in range(1,n + 1):
    x = int(input())
    f1 = fee(x,t1,p1,q1)
    f2 = fee(x,t2,p2,q2)
    if f1 > f2:
        choose = 2
        cost = f2
    elif
    else:
        choose = 2
        total += f2
    print(f"选择{choose}")
    if choose = f2:
       c2 += 1
print(total,c2)



