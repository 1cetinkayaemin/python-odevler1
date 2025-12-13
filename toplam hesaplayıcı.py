sayı=int(input("bir sayı giriniz: "))
toplam=0
for i in range(sayı+1):
    toplam+=i
print(f"girilen sayıya kadar olan sayıların toplamı = {toplam}")