import random

x =random.randint(1,100)

def bulmaca():
    while True:
        girdi=int(input("bir sayı giriniz: "))
        if girdi<x:
            print(" yukarı çık")
        elif girdi>x:
            print("aşağı in")
        else:
            print("tebrikler sayıyı buldunuz!!!")
            break
bulmaca()