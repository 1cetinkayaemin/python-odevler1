import re

def sifre_kontrol(sifre):
    if len(sifre)>=8:
        rakam=re.search(r"[A-Z]",sifre)
        sayi=re.search(r"[0-9]",sifre)
        ozel=re.search(r"[!@#$%&*+-]",sifre)
        if rakam and sayi and ozel:
            return "guclu sifre"
        else:
            return "zayif sifre"
    else:
        return "sifre cok kisa!"    

if __name__ == "__main__":
    sifre=input("bir sifre giriniz: ")
   
    sonuc=sifre_kontrol(sifre)
    print(sonuc)
   
  