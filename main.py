# ==========================================
# ÖĞRENCİ NOT TAKİP SİSTEMİ (Geliştirilmiş Versiyon - V2)
# ==========================================

def menu_goster():
    print("\n--- ÖĞRENCİ NOT TAKİP SİSTEMİ ---")
    print("1. Yeni Öğrenci Ekle")
    print("2. Öğrencileri Listele")
    print("3. Öğrenci Notu Güncelle")  # (Yeni Eklendi - İşlem 3)
    print("4. Öğrenci Sil")            # (Yeni Eklendi - İşlem 4)
    print("5. Çıkış")                  # (İşlem 5)
    print("---------------------------------")

def ogrenci_ekle(ogrenci_listesi):
    print("\n--- Yeni Öğrenci Ekleme ---")
    isim = input("Öğrencinin Adı Soyadı: ").strip()
    
    if not isim:
        print("❌ HATA: Öğrenci ismi boş bırakılamaz!")
        return

    # HATA KONTROLÜ 1: Sayısal veri girişi kontrolü
    try:
        vize = float(input("Vize Notu (0-100): "))
        final = float(input("Final Notu (0-100): "))
        
        if not (0 <= vize <= 100 and 0 <= final <= 100):
            print("❌ HATA: Notlar 0 ile 100 arasında olmalıdır!")
            return
            
    except ValueError:
        print("❌ HATA: Lütfen notlar için geçerli bir sayısal değer giriniz!")
        return

    ortalama = (vize * 0.4) + (final * 0.6)
    
    ogrenci = {
        "isim": isim,
        "vize": vize,
        "final": final,
        "ortalama": ortalama
    }
    ogrenci_listesi.append(ogrenci)
    print(f"✅ Başarılı: '{isim}' sisteme kaydedildi.")

def ogrencileri_listele(ogrenci_listesi):
    print("\n--- Kayıtlı Öğrenciler ---")
    if not ogrenci_listesi:
        print("ℹ️ Henüz sisteme kayıtlı öğrenci bulunmamaktadır.")
        return

    for sira, ogr in enumerate(ogrenci_listesi, 1):
        print(f"{sira}. {ogr['isim']} -> Vize: {ogr['vize']}, Final: {ogr['final']}, Ortalama: {ogr['ortalama']:.2f}")

def not_guncelle(ogrenci_listesi):
    print("\n--- Öğrenci Notu Güncelleme ---")
    if not ogrenci_listesi:
        print("ℹ️ Güncellenecek öğrenci bulunmamaktadır.")
        return

    ogrencileri_listele(ogrenci_listesi)
    
    # HATA KONTROLÜ 2: Geçersiz sıra numarası veya harf girişi kontrolü
    try:
        sira = int(input("\nNotunu güncellemek istediğiniz öğrencinin sıra numarasını girin: "))
        if 1 <= sira <= len(ogrenci_listesi):
            hedef_ogr = ogrenci_listesi[sira - 1]
            print(f"\n🔄 '{hedef_ogr['isim']}' için yeni notları giriniz:")
            
            yeni_vize = float(input("Yeni Vize Notu: "))
            yeni_final = float(input("Yeni Final Notu: "))
            
            if not (0 <= yeni_vize <= 100 and 0 <= yeni_final <= 100):
                print("❌ HATA: Notlar 0 ile 100 arasında olmalıdır!")
                return
                
            hedef_ogr['vize'] = yeni_vize
            hedef_ogr['final'] = yeni_final
            hedef_ogr['ortalama'] = (yeni_vize * 0.4) + (yeni_final * 0.6)
            print(f"✅ Başarılı: {hedef_ogr['isim']} isimli öğrencinin notları güncellendi.")
        else:
            print("❌ HATA: Geçersiz sıra numarası girdiniz!")
    except ValueError:
        print("❌ HATA: Lütfen geçerli bir sayı giriniz!")

def ogrenci_sil(ogrenci_listesi):
    print("\n--- Öğrenci Silme ---")
    if not ogrenci_listesi:
        print("ℹ️ Silinecek öğrenci bulunmamaktadır.")
        return

    ogrencileri_listele(ogrenci_listesi)
    
    # HATA KONTROLÜ 3: İndeks kontrolü
    try:
        sira = int(input("\nSilmek istediğiniz öğrencinin sıra numarasını girin: "))
        if 1 <= sira <= len(ogrenci_listesi):
            silinen = ogrenci_listesi.pop(sira - 1)
            print(f"✅ Başarılı: '{silinen['isim']}' sistemden tamamen silindi.")
        else:
            print("❌ HATA: Geçersiz sıra numarası girdiniz!")
    except ValueError:
        print("❌ HATA: Lütfen geçerli bir tam sayı giriniz!")

def ana_program():
    ogrenciler = [] 
    
    while True:
        menu_goster()
        secim = input("Yapmak istediğiniz işlemi seçin (1-5): ").strip()
        
        if secim == "1":
            ogrenci_ekle(ogrenciler)
        elif secim == "2":
            ogrencileri_listele(ogrenciler)
        elif secim == "3":
            not_guncelle(ogrenciler)
        elif secim == "4":
            ogrenci_sil(ogrenciler)
        elif secim == "5":
            print("👋 Uygulamadan çıkılıyor. İyi günler!")
            break
        else:
            print("❌ HATA: Lütfen 1 ile 5 arasında geçerli bir menü seçeneği giriniz!")

if __name__ == "__main__":
    ana_program()
