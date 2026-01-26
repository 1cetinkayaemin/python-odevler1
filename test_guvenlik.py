from iyi_kotu_sifre import sifre_kontrol 

def test_guclu_sifre():
    # İddia: Bu şifre "guclu sifre" dönmeli
    assert sifre_kontrol("Polaris2025!") == "guclu sifre"

def test_sayi_yoksa_hata_ver():
    # İddia: Sayı yoksa "zayif sifre" dönmeli
    assert sifre_kontrol("SadeceYazi!") == "zayif sifre"

def test_kisa_sifre():
    # İddia: Çok kısaysa senin fonksiyona göre None ya da hata mesajı dönmeli
    # (Senin son kodunda return eklemediysen None döner, eklediysen o metni yazmalısın)
    assert sifre_kontrol("Kisa1!") == "sifre cok kisa!"
