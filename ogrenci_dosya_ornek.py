dosya_adi = "notlar.txt"

while True:
    print("=== ÖĞRENCİ NOT SİSTEMİ ===")
    print("1 - Öğrenci ekle")
    print("2 - Öğrencileri listele")
    print("3 - Öğrenci sil")
    print("4 - Çıkış")

    secim = input("Seçiminiz: ")

    # 1) ÖĞRENCİ EKLE
    if secim == "1":
       '''
       Yapılacak
       '''

    # 2) ÖĞRENCİLERİ LİSTELE
    elif secim == "2":
        try:
            f = open(dosya_adi, "r", encoding="utf-8")
            satirlar = f.readlines()
            f.close()
        except FileNotFoundError:
            print("Henüz hiç öğrenci eklenmemiş.\n")
            continue

        if len(satirlar) == 0:
            print("Dosyada öğrenci yok.\n")
            continue

        print("\nKAYITLI ÖĞRENCİLER:")
        
        for i in range(len(satirlar)):
            satir = satirlar[i].strip() 
            parcalar = satir.split(",")   
            if len(parcalar) == 2:
                ad = parcalar[0]
                notu = parcalar[1]
            else:
                ad = satir
                notu = "?"
            print(str(i + 1) + ") " + ad + " - Not: " + notu)
        print()

    # 3) ÖĞRENCİ SİL
    elif secim == "3":
        try:
            f = open(dosya_adi, "r", encoding="utf-8")
            satirlar = f.readlines()
            f.close()
        except FileNotFoundError:
            print("Henüz hiç öğrenci eklenmemiş.\n")
            continue

        if len(satirlar) == 0:
            print("Dosyada silinecek öğrenci yok.\n")
            continue

        # Önce listeyi göster
        print("\nKAYITLI ÖĞRENCİLER:")
        for i in range(len(satirlar)):
            satir = satirlar[i].strip()
            parcalar = satir.split(",")
            if len(parcalar) == 2:
                ad = parcalar[0]
                notu = parcalar[1]
            else:
                ad = satir
                notu = "?"
            print(str(i + 1) + ") " + ad + " - Not: " + notu)

        sil_no = input("\nSilmek istediğiniz öğrencinin numarası: ")

        if not sil_no.isdigit():
            print("Geçerli bir sayı girilmedi.\n")
            continue

        sil_no = int(sil_no)

        if sil_no < 1 or sil_no > len(satirlar):
            print("Geçersiz numara.\n")
            continue

        
        silinen = satirlar.pop(sil_no - 1)

        with open(dosya_adi, "w", encoding="utf-8") as f:
            f.writelines(satirlar)

        print("Kayıt silindi.\n")

    # 4) ÇIKIŞ
    elif secim == "4":
        print("Programdan çıkılıyor...")
        break

    else:
        print("Geçersiz seçim, tekrar deneyin.\n")
