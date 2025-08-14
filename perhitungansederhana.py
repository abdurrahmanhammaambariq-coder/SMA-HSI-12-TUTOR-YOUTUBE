# latihan konversi satuan temperature

# program konversi celcius ke satuan lain 

print("\nPROGRAM KONVERSI TEMPERATUR\n")

celcius = float(input('Masukan suhu dalam celcius:'))
print("suhu adalah", celcius, "Celcius")

# reamur 
reamur = (4/5) * celcius
print("suhu dalam reamur adalah", reamur, "Reamur")

# fahrenheit
fahrenheit = ((4/5) * celcius) + 32
print("suhu dalam fahrenheit adalah", fahrenheit, "Fahrenheit")

# kelvin 
kelvin = celcius + 273
print("suhu dalam kelvin adalah", kelvin,"Kelvin")

print("=====Fahrenheit ke kelvin=====")
fahrenheit = float(input("Masukan Suhu Fahrenheit : "))
celcius    = (5/9) * (fahrenheit - 32)
kelvin     = (celcius + 273)
print("Suhu dalam Kelvin : ", kelvin)

print("=====kelvin ke fahrenheit======")
kelvin     = float(input("Masukan Suhu Dalam kelvin : "))
celcius    = kelvin - 273
fahrenheit = ((9/5) * celcius) + 32
print("suhu dalam fahrenheit : ", fahrenheit)
