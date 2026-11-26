numbers = [0, 3, 6, 9, 12]
gen1 = (number // 3 for number in numbers if number > 0)
values = list(gen1)
gen2 = (number // 3 for number in numbers if number > 0)
results = tuple(gen2)

print(values)
print(results)
