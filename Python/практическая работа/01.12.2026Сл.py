#1
kart = {
    "name": "Егор",
    "age": 17,
    "group": "РПО 26/1"
}
print(kart["name"])
print(kart["age"])
print(kart["group"])
#2
product = {
    "name": "Тетрадь",
    "price": 40
}
product["price"] = 55
product["count"] = 3
print(product)
#3
words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}
print(words.get("book"))
print(words.get("sun", "Перевод не найден"))
#4
backpack = {
    "тетрадь": 3,
    "ручка": 2,
    "яблоко": 1
}
del backpack["яблоко"]
print("яблоко" in backpack)
print(len(backpack))
#5
prices = {
    "хлеб": 50,
    "молоко": 90,
    "сыр": 150
}

for product, price in prices.items():
    print(product, "-", price, "руб.")