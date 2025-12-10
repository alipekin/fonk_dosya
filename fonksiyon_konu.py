def merhaba():
    print("Merhaba")


def topla(a, b):
    print("Toplam:", a + b)


def kare(x):
    sonuc = x * x
    return sonuc


def ortalama(a, b, c):
    toplam = a + b + c
    return toplam / 3


def buyuk_olan(a, b):
    if a > b:
        return a
    else:
        return b



merhaba()

topla(3, 7)
topla(10, 25)

sayi = 5
print(sayi, "sayısının karesi:", kare(sayi))

print("10, 20, 40 sayılarının ortalaması:", ortalama(10, 20, 40))

print("15 ile 9 sayısından büyük olan:", buyuk_olan(15, 9))
