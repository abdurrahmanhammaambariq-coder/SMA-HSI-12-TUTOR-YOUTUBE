# data yang di masukan pasti string
#data = input("Masukan data: ")

#print("data =", data,"type =", type(data))

# jka kita ingin mengambil int, maka
#angka = int(input("masukan angka: "))
#angka = float(input("masukan angka: "))

#print("data =", angka,"type =", type(angka))

# bagaimana dengan boolean 
#biner = bool(int(input("masukan nilai boolean: "))) # jika mau baca nilai boolean maka harus masukan tipe data yang lain

#print("data =", biner,"type =", type(biner))


# operasi aritmatika
a = 12
b = 3

# operasi tambahan
hasil = a + b
print(a,'+',b,'=',hasil)

# operasi kurang
hasil = a - b
print(a,'-',b,'=',hasil)

# operasi perkalian
hasil = a * b
print(a,'*',b,'=',hasil)

# operasi pembagian
hasil = a / b
print(a,'/',b,'=',hasil)

# operasi eksponen (pangkat) **
hasil = a ** b
print(a,'**',b,'=',hasil)

# operasi modulus
hasil = a % b
print(a,'%',b,'=',hasil)# ini adalah hasil sisanya bukan pembagiannya

# operasi floor division //
hasil = a // b
print(a,'//',b,'=',hasil)# ini adalah pembagiannya bukan hasil sisanya

# prioritas operasi, operational precedence

x = 3
y = 4
z = 5

hasil = x ** y * z + x / y - y % z // x
print(x,"**",y,"*",z,"+",x,"/",y,"-",y,"%",z,"//",x,"=",hasil)

