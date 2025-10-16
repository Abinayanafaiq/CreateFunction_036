try:
    suhu = float(input('inputkan besaran Suhu: '))
except ValueError as e:
    print(e)
    exit()
format_suhu = input("format suhu (c/f/k): ")
konversi_suhu = input("Konversi suhu (c/f/k): ")
hasil = ""

if(format_suhu == konversi_suhu):
    hasil = f'{suhu} {format_suhu}'

# x adalah suhu
# y adalah format suhu

def konversiSuhu(x, y, z):
    global hasil
    if y == 'c' and z == 'f':
        f = (9/5) * x + 32
        hasil = f'{f}{z.upper()}'
        return hasil
    elif y == 'c' and z == 'k' : 
        k = x + 273.15
        hasil = f'{k}{z.upper()}'
        return hasil
    elif y == 'f' and z == 'c':
        c = (x - 32) * (5/9)
        hasil = f'{c}{z.upper()}'
        return hasil
    elif y == 'f' and z == 'k':
        k = (5/9) * x + 459.67
        hasil = f'{k}{z.upper()}'
        return hasil
    elif y == 'k' and z == 'c':
        c = x - 273.15
        hasil = f'{c}{z.upper()}'
        return hasil
    elif y == 'k' and z == 'f':
        f = (x-273.15) * (9/5) + 32
        hasil =  f'{f}{z.upper()}'
        return hasil
    else : 
        hasil = "konversi nilai tidak valid"
        return hasil


print(hasil)