n = int(input())
a_set = set(map(int, input().split()))

m = int(input())
if m > 0:
    sign_list = list(map(int, input().split()))
else:
    sign_list = []

sign_set = set(sign_list) & a_set
not_sign = sorted(a_set - sign_set)

print(len(sign_set))
if not_sign:
    print(' '.join(map(str, not_sign)))
else:
    print("NONE")
