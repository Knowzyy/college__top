#1
def form_text():
    print("“Don't let the noise of others' opinions")
    print("drown out your own inner voice.”")
    print("Steve Jobs".rjust(40))
form_text()
#2
def chet(a, b):
    for i in range(a + 1, b):
        if i % 2 != 0:
            print(i, end=" ")
chet(6, 66)
#3 не понимаю как
#4
def maxim(a, b, c, d):
    return max(a, b, c, d)

result = maxim(20, 33, 444, 555)
print(result)
#5
def summa(a, b):
    return a + b

result = summa(44, 77)
print(result)
#6 
def prime(a):
    if a < 2:
        return False
    for i in range(2, a):
        if a % i == 0:
            return False
    if a % 1 == 0 and a % a == 0:
        return True
    else:
        return False
    
result = prime(11)
print(result)
#7 тоже не понимаю как это организовать