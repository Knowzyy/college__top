#1
def minn(lst):
    mini = min(lst)
    return lst.index(mini)

result = minn([5, 10, 11])
print(result)
#2
def anagramm(agr1, agr2):
    agr1 = agr1.lower().replace(" ", "")
    agr2 = agr2.lower().replace(" ", "")

    return sorted(agr1) == sorted(agr2)

result = anagramm("танк", "кнат")
print(result)
#3
def sort(text):
    num = text.split()
    num.sort(key=int)
    return " ".join(num)

result = sort("3 2 1 4")
print(result)