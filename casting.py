# kita belajar casting 
# merubah dari situs tipe ke tipe
# tipe data = int, float, str, bool

## INTEGER
print("====INT====")
data_int = 9
print("data =", data_int,"type =",type(data_int))

data_float = float(data_int)
data_str = str(data_int)
data_bool = bool(data_int)# akan false jika int = 0
print("data =", data_float,"type =",type(data_float))
print("data =", data_str,"type =",type(data_str))
print("data =", data_bool,"type =",type(data_bool))

## FLOAT
# data float 
print("====FLOAT====")
data_float = 0
print("data =", data_float,"type =",type(data_float))

data_int = int(data_float)
data_str = str(data_float)
data_bool = bool(data_float)# akan false jika float = 0
print("data =", data_int,"type =",type(data_int))
print("data =", data_str,"type =",type(data_str))
print("data =", data_bool,"type =",type(data_bool))

## BOOLEAN
# data boolean 
print("====BOOLEAN====")
data_bool = True
print("data =", data_bool,"type =",type(data_bool))

data_int = int(data_bool)
data_str = str(data_bool)
data_float = float(data_bool)# akan false jika bool = 0
print("data =", data_int,"type =",type(data_int))
print("data =", data_str,"type =",type(data_str))
print("data =", data_float,"type =",type(data_float))

## STRING
# data string 
print("====STRING====")
data_str = "0"
print("data =", data_str,"type =",type(data_str))

data_int = int(data_str)
data_float = float(data_str)# akan di bulatkan ke bawah
data_bool = bool(data_str)# akan false jika bool = 0
print("data =", data_int,"type =",type(data_int))
print("data =", data_float,"type =",type(data_float))
print("data =", data_bool,"type =",type(data_bool))




