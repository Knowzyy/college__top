#1
ss = ({"apple": 3, "pear": 5})

print(ss)
#2
k = {"apple": 3, "pear": 5}
key = input("введите ключ: ")

if key in k:
    print("есть")
else:
    print("нет")
#3
a = {"a": 1, "b": 2}
b = {"b": 3, "c": 4}
a.update(b)

print(a)
#4
x = {"a": 10, "b": 25, "c": 7}
key = max(x, key=x.get)

print(key)

