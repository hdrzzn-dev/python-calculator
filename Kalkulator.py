def tambah(a,b):
    return a + b
def kurang(a,b):
    return a - b
def kali(a,b):
    return a * b
def bagi(a,b):
    return a / b
def pangkat(a,b):
    return a ** b
def modulus(a,b):
    return a % b
def akar(a):
    return a ** 0,5
while True:
    print("=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Pangkat")
    print("6. Modulus")
    print("7. Akar")
    print("8. keluar")
    pilihan=input("Pilih Menu:")
    if  pilihan == "8":
        print("Dadah")
        break
    elif pilihan == "1":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        print("Hasil =",tambah(angka1,angka2))
    elif pilihan == "2":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        print("Hasil =",kurang(angka1,angka2))
    elif pilihan == "3":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        print("Hasil =",kali(angka1,angka2))
    elif pilihan == "4":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        if angka == 0:
            print("Gak bisa dibagi 0 woi")
        print("Hasil =",bagi(angka1,angka2))
    elif pilihan == "5":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        print("Hasil =",pangkat(angka1,angka2))
    elif pilihan == "6":
        angka1=int(input("Angka Pertama:"))
        angka2=int(input("Angka Kedua:"))
        print("Hasil =",modulus(angka1,angka2))
    elif pilihan == "7":
        angka1=int(input("Masukkan Angka:"))
        print("Hasil =",akar(angka1))
    else:
        print("Menu Tidak ada")