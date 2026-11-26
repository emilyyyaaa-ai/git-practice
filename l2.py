n = int(input())
accepted = 0
rejected = 0
payments_tuple_list = []
quantities = [0,0,0]
order_no = 1
for _ in range(n):
    parts = input().split()
    valid = True
    try:
        kind = int(parts[0])
        quantity = int(parts[1])
        member = int(parts[2])
    except (ValueError,IndexError):
        valid = False
    else:
        if not (1<=kind<=3 and 1 <= quantity <= 20 and member in (0,1)):
            valid = False

price_unit = (1200,1500,1800)
def price_one(kind,quantity,member):
    unit = price_unit[kind-1]
    origin = unit * quantity
    if member == 1:
        after = int(origin * 0.9)
    else:
        after = origin
    if after >= 5000:
        after -= 800
    return after


if valid:
    accepted += 1
    pay = price_one(kind,quantity,member)
    payments_tuple_list.append((order_no,pay))
    quantities[kind-1] += quantity
else:
    rejected += 1
order_no += 1


payments = [p for oid,p in payments_tuple_list]
total_fen = sum(payments)
revenue = total_fen / 100

if payments:
    sorted_pay = sorted(payments,reverse = True)
    top = sorted_pay[:2]
    max_val = max(payments)
    max_ids =[oid for oid,p in payments_tuple_list if p == max_val] 
else:
    top = []
    max_ids = []
    quantities = [0,0,0]


print(f"accepted {accepted}")
print(f"rejected {rejected}")
print(f"payments {payments}")
print(f"revenue {revenue:.2f}")
print(f"quantities {quantities}")
print(f"top {top}")
print(f"max_ids {max_ids}")
