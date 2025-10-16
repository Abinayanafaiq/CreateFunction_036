luas = lambda jarijari : 3.14159 * jarijari ** 2

try:
    jari = float(input("Masukan jari jari: "))
    result = luas(jari)
    print(f'Luas dari lingkaran dengan jari jari {jari} adalah {result}')
except ValueError as e :
    print("Nilai jari jari harus angka ")
    exit()