def digit_sum(n):
    s = 0
    while n > 0:
        s += n % 10
        n = n // 10
    return s


left,right = map(int,input().split())
number = 0
sum = 0
alist = []

for i in range(left,right + 1):
    if i % 7 == 0 and digit_sum(i) % 3 == 0:
        number += 1
        total += i
        alist.append(i)
        max_number = max(alist)
        min_number = min(alist)
        print(number + "" + total)
        print(max_number + "" + min_number)
    else:
        print("NONE")
        
