def cost(X,Y,Z):
        
    cost_total = X * 6 + Y * 8 + Z * 10

    return cost_total


n,budget = map(int,input().split())




for X in range(1,budget // 6 + 1):
    for Y in range(1,budget // 8 + 1):
        for Z in range(1,budget // 10 + 1):
            if cost(X,Y,Z) <= budget and X + Y + Z == n:
                print(X,Y,Z)


