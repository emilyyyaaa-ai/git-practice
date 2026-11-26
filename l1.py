raw = [72,88,60,95,88,54]
snapshot = raw[::]
shard = raw
print(raw)
print(snapshot)
print(shard is raw)

raw.append(82)
raw.extend([60,91])
raw.insert(0,66)
print(raw)

count88 = raw.count(88)
pos88 = raw.index(88)
raw.remove(88)

print(raw)

head = raw.pop(0)
tail = raw.pop()
print(head,tail,raw)

raw[2:3] = [78,85,90]
print(raw)

raw[:0] = [64,64]
print(raw)

del raw[::3]
print(raw)

sampled = raw[-1:0:-2]
print(sampled,raw)
#0是结尾，无法被选中

sampled = raw[1:6:2]
print(raw)
#sampled中的数量小于raw中的

raw[-3:-1] = []
print(raw)

sort_result = raw.sort()
print(raw,sort_result)
#原列表不变，.sort在原地排序，拿到Nome

reverse_result = raw.reverse()
print(raw,sort_result)
#排序从小到大，反转只颠倒顺序

selected = raw[0:2]
qualified = [ i for i in raw if i >= 70]
print(selected,qualified)

report = (len(raw),sum(raw),min(raw),max(raw),count88,pos88,tuple(qualified))
print(report)

raw.clear()
print(raw,shard,snapshot,report)
#shared和raw只是名字不同，而snapshout是一个新列表
#clear是清除元素，del删除全部，包括raw这个函数名



