import re
with open ("lvl2_bozuk_veri.txt","r") as bozuk:
    icindeki=bozuk.read()

mailler=re.findall(r"[a-z0-9A-Z._%+]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+",icindeki)

with open("lvl2_temiz_veri.txt","w") as temiz:
    for mail in mailler:
        temiz.write(mail + "\n")

telefon_nolar=re.findall(r"(?:\+9)?\(?0?[.,() -]*\d{3}\)?[.,() -]*\d{3}[.,() -]*\d{2}[.,() -]*\d{2}",icindeki)

with open("lvl2_temiz_veri.txt","a") as cleana:
    for numara in telefon_nolar:
        cleana.write(numara +"\n")
       