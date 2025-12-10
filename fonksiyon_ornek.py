# ==========================
#  FONKSİYON TANIMLARI
# ==========================

def topla(a, b):
    
    return a + b


def cikar(a, b):
    
    return a - b


def carp(a, b):
    
    return a * b


def bol(a, b):
    
    if b == 0:
        print("Bir sayı 0'a bölünemez!")
        return None  # Geçersiz durum
    return a / b


def kare(a):
    
    return a * a


def kup(a):
    
    return a * a * a


def faktoriyel(n):
    
    if n < 0:
        print("Negatif sayının faktöriyeli hesaplanamaz.")
        return None

    sonuc = 1
    i = 1
    while i <= n:
        sonuc = sonuc * i
        i = i + 1

    return sonuc


def ortalama_hesapla(sayi_listesi):
    
    if len(sayi_listesi) == 0:
        print("Boş liste için ortalama hesaplanamaz.")
        return None

    toplam = 0
    i = 0
    while i < len(sayi_listesi):
        toplam = toplam + sayi_listesi[i]
        i = i + 1

    ortalama = toplam / len(sayi_listesi)
    return ortalama


def maksimum_bul(a, b, c):
    
    en_buyuk = a

    if b > en_buyuk:
        en_buyuk = b

    if c > en_buyuk:
        en_buyuk = c

    return en_buyuk



def iki_sayi_al():
    """Kullanıcıdan iki sayı alır ve ikili olarak döndürür."""
    a = float(input("Birinci sayıyı girin: "))
    b = float(input("İkinci sayıyı girin: "))
    return a, b


def tek_sayi_al():
    """Kullanıcıdan tek bir sayı alır ve döndürür."""
    a = float(input("Bir sayı girin: "))
    return a


def tam_sayi_al():
    """Kullanıcıdan tam sayı alır ve döndürür."""
    n = int(input("Bir tam sayı girin: "))
    return n


def liste_olustur():

    adet = int(input("Kaç tane sayı gireceksiniz? "))
    sayilar = []

    i = 0
    while i < adet:
        s = float(input(str(i + 1) + ". sayıyı girin: "))
        sayilar.append(s)
        i = i + 1

    return sayilar


# ==========================
#  MENÜ VE ANA PROGRAM
# ==========================

def menu_yazdir():
    """Ekrana menüyü yazdırır."""
    print("\n=== MATEMATİK FONKSİYONLARI ===")
    print("1) Toplama")
    print("2) Çıkarma")
    print("3) Çarpma")
    print("4) Bölme")
    print("5) Kare alma")
    print("6) Küp alma")
    print("7) Faktöriyel hesaplama")
    print("8) Ortalama hesaplama")
    print("9) Üç sayıdan en büyüğünü bulma")
    print("0) Çıkış")


def main():
    
    while True:
        menu_yazdir()
        secim = input("Seçiminiz: ")

        if secim == "1":
            # Toplama
            a, b = iki_sayi_al()
            sonuc = topla(a, b)
            print("Sonuç:", sonuc)

        elif secim == "2":
            # Çıkarma
            a, b = iki_sayi_al()
            sonuc = cikar(a, b)
            print("Sonuç:", sonuc)

        elif secim == "3":
            # Çarpma
            a, b = iki_sayi_al()
            sonuc = carp(a, b)
            print("Sonuç:", sonuc)

        elif secim == "4":
            # Bölme
            a, b = iki_sayi_al()
            sonuc = bol(a, b)
            if sonuc is not None:
                print("Sonuç:", sonuc)

        elif secim == "5":
            # Kare alma
            a = tek_sayi_al()
            sonuc = kare(a)
            print("Sonuç:", sonuc)

        elif secim == "6":
            # Küp alma
            a = tek_sayi_al()
            sonuc = kup(a)
            print("Sonuç:", sonuc)

        elif secim == "7":
            # Faktöriyel
            n = tam_sayi_al()
            sonuc = faktoriyel(n)
            if sonuc is not None:
                print(str(n) + " sayısının faktöriyeli:", sonuc)

        elif secim == "8":
            # Ortalama
            sayilar = liste_olustur()
            sonuc = ortalama_hesapla(sayilar)
            if sonuc is not None:
                print("Sayıların ortalaması:", sonuc)

        elif secim == "9":
            # Maksimum bulma
            print("Üç sayı girin:")
            a = float(input("1. sayı: "))
            b = float(input("2. sayı: "))
            c = float(input("3. sayı: "))
            sonuc = maksimum_bul(a, b, c)
            print("En büyük sayı:", sonuc)

        elif secim == "0":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim! Lütfen 0-9 arasında bir değer girin.")


if __name__ == "__main__":
    main()
