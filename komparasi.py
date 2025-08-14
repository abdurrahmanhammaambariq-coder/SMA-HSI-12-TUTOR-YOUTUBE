# setiap hasil dari operasi adalah boolean

# >,<,>=,<=,==,=!,is, is not

a = 4
b = 2

# lebih besar dari >
print('====== lebih besar dari (>)')
hasil = a > 3
print(a,">",3,"=",hasil)
hasil = b > 3
print(b,">",3,"=",hasil)
hasil = b > 2
print(b,">",2,"=",hasil)


# lebih besar dari >
print('====== lebih kecil dari (<)')
hasil = a < 3
print(a,"<",3,"=",hasil)
hasil = b < 3
print(b,"<",3,"=",hasil)
hasil = b < 2
print(b,"<",2,"=",hasil)

# lebih dari sama dengan >=
print('====== lebih dari sama dengan (>=)')
hasil = a >= 3
print(a,">=",3,"=",hasil)
hasil = b >= 3
print(b,">=",3,"=",hasil)
hasil = b >= 2
print(b,">=",2,"=",hasil)

# kurang dari sama dengan <=
print('====== kurang dari sama dengan (<=)')
hasil = a <= 3
print(a,"<=",3,"=",hasil)
hasil = b <= 3
print(b,"<=",3,"=",hasil)
hasil = b <= 2
print(b,"<=",2,"=",hasil)

# sama dengan ==
print('====== sama dengan (==)')
hasil = a == 3
print(a,"==",3,"=",hasil)
hasil = b == 3
print(b,"==",3,"=",hasil)
hasil = b == 2
print(b,"==",2,"=",hasil)

# tidak sama dengan !=
print('====== tidak sama dengan (!=)')
hasil = a != 3
print(a,"!=",3,"=",hasil)
hasil = b != 3
print(b,"!=",3,"=",hasil)
hasil = b != 2
print(b,"!=",2,"=",hasil)


# 'is' sebagai komperasi object identity 
print('======= object identity (is)')
x = 5
y = 5 # ini adalah assigment membuat object
print('nilai x =',x,',id = ',hex(id(x)))
print('nilai x =',y,',id = ',hex(id(y)))
hasil = x is y
print('x is y', hasil)

# 'is not' sebagai komperasi object identity 
x = 5
y = 6 # ini adalah assigment membuat object
print('nilai x =',x,',id = ',hex(id(x)))
print('nilai x =',y,',id = ',hex(id(y)))
hasil = x is not  y
print('x is y', hasil)

# operasi logika atau boolean 

# not,or,xor,and

# NOT
print('====NOT=====')
a = False
c = not a
print('data a =',a)
print('------------ NOT')
print('data c =',c)

# OR
print('====OR=====')
a = False
b = False
c = a or b
print(a, 'OR',b,'=',c)

a = False
b = True
c = a or b
print(a, 'OR',b,'=',c)

a = True
b = False
c = a or b
print(a, 'OR',b,'=',c)

a = True
b = True
c = a or b
print(a, 'OR',b,'=',c)
