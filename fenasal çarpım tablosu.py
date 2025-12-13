print("çarpım tablosu")

for i in range(9):
    print(f"\n{i+1}ler basamağı",end=":")
    for j in range(9):
        print((i+1)*(j+1) ,end=",")
    