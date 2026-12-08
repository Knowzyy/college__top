#1
ss = ({"apple": 3, "pear": 5})

print(ss)
#2
sum_a = {"a": 10, "b": 20}
summa = sum(sum_a.values())

print(summa)
#3
k = {"apple": 3, "pear": 5}
key = input("введите ключ: ")

if key in k:
    print("есть")
else:
    print("нет")
#4
a = {"a": 1, "b": 2}
b = {"b": 3, "c": 4}
a.update(b)

print(a)
#5
x = {"a": 10, "b": 25, "c": 7}
key = max(x, key=x.get)

print(key)

