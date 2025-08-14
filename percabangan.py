# Latihan

# kalkulator sederhana 
print(10*"=")
print("Kalkulator Sederhana")
print(20*"=" + "\n")

angka_1 = float(input("masukan angka 1 ="))
operator =input("operator (+,-,x,/) : ")
angka_2 = float(input("masukan angka 2 ="))

# percabangan 

if operator == "+":
    hasil = angka_1 + angka_2
    print(f"Hasil adalah {hasil}") 
elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"Hasil adalah {hasil}") 
elif operator == "x" or operator == "*":# jika kamu pengen masukinnya bintang buka x
    hasil = angka_1 * angka_2
    print(f"Hasil adalah {hasil}") 
elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"Hasil adalah {hasil}") 
else:
    print("masukin yang bener dong!, aku pusing")

print("Akhir dari program, Terima gajih!")




