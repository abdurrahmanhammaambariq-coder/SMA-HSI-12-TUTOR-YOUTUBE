# continue 
angka = 0
print(f"ini adalah angka --> {angka}")

while angka < 5:
    angka += 1
    print(f"ini adalah angka --> {angka}") # aksi 1
    
    if angka == 4:
        print("nice!!!")
        continue # akan membuat loop meloncat ke step selanjutnya

    print("Noob") # aksi 2 maka akan di skip jika ada continue 

print("ok")









