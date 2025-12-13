import datetime
vize= input("vize tarihinizi giriniz(gün ay yıl şeklinde)")
vize_tarihi=datetime.datetime.strptime(vize,"%d %m %Y")
kalansüre= vize_tarihi-datetime.datetime.now().replace(microsecond=0,second=0)
print("vizenize kalan süre:",kalansüre)