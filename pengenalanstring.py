# pengenalan string

data = "ini adalah string"
print(data)
print(type(data))

# 1. cara membuat string

'''
  1. dengan menggunakan single quote '...'
  2. dengan menggunakan double quote "..."
'''

data = 'Menggunakan single quote'
print(data)

data = "Menggunakan double qoute"
print(data)

print('"Hallo, apa kabar?"')
print("'Hallo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. menggunakan tanda \

# membuat tanda ' menjadi string
print('mari sholat jum\'at') # tanda ' berubah menjadi string
print('g\'day, isn\'t it?') # tanda ' berubah menjadi string

# backlash
print("C:\\user\\Ucup")

# tab 
print("ucup\tnyanyi, semakin jauh")# fungsi \t mengasih spase untuk si nyanyi jadi bukan di longkap

# backspace
print("ucup  \bnyanyi, semakin dekat")# fungsi \b merapatkan spase untuk si nyanyi jadi bukan di longkap

# newline 
print("baris pertama, \nbaris kedua.")# ini akan memisah membuat paragraf baru
print("baris pertama, \rbaris kedua.")# ini akan memisah membuat paragraf baru tapi akan ketambah 1 huruf
print("baris pertama, \r\nbaris kedua.")# ini akan menormalkan kembali (memisah membuat paragraf baru)

# 1LF -> line feed -> unix,linux,macos 
# 2CR -> carrige return -> commodore, acorn, lisp 
# 3CRLF -> line feed carrige return di pakai oleh windows

# hati-hati
print("C:\\new folder")# akan salah pathnya jika di tambah maka benar

# jika kalian banyak seperti di atas maka mending menggunakan raw
# menggunakan raw
print(r'C:\new folder')

# multiline literal string
print("""
Nama : bariq
Kelas : 12      
""")

# multiline literal string dan RAW
print(r"""
Nama : bariq
Kelas : 12 SMA\new normal
Web : www.ucup.com/newID      
""")

# operasi dan manipulasi 

# 1. menyambung string (concatenate)
nama_pertama = "abdur"
nama_tengah = "r"
nama_akhir = "ahman"

nama_lengkap = nama_pertama + nama_tengah + nama_akhir
print(nama_lengkap)

# 2. Menghitung Panjang string
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " = " + str(panjang))# kenapa harus pakai str karena numbers

# 3. operator untuk string

# mengecek apakah ada kompenen char atau string di string 

d = "d"
status = d in nama_lengkap
print( d + " ada di " + nama_lengkap + " = " + str(status))

b = "b"
status = b not in nama_lengkap
print( b + " tidak ada di " + nama_lengkap + " = " + str(status))

# Mengulang string
print(19*"ok")

# indexing
print("index ke-0: " + nama_lengkap[0])
print("index ke-4: " + nama_lengkap[4])
print("index ke-(-1): " + nama_lengkap[-1])
print("index ke-(-4): " + nama_lengkap[-4])
print("index ke-[0:3]: " + nama_lengkap[0:3])
print("index ke-[0,2,4,6]: " + nama_lengkap[0:7:5])

# item paling kecil
print("paling kecil : " + min(nama_lengkap))

# item paling besar
print("paling besar : " + max(nama_lengkap))

ascii_code = ord(" ")
print("ASCII code untuk spasi adalah " + str(ascii_code))
data = 117
print("char untuk ASCII 117 adalah " + chr(data))

# 4. operator dalam bentuk method

data = "otong si opong di potong"
jumlah = data.count("o")
print("jumlah data o pada " + data +" = "+ str(jumlah))