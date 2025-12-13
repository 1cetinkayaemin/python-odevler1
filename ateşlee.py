sayi=int(input("lütfen bir sayi giriniz: "))
if sayi<0:
    print("lütfen 0 -100 arasında bir sayı seçiniz")

else:
    for i in range(sayi):
        a= int(sayi-i)
        print(f"{a}")

if sayi>=0:
    print("ateşlee")