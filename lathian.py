import math


# Variabel dan Tipe data
angka_int = 10               
angka_float = 3.14           
teks_str = "Belajar gass"  
daftar_list = [1, 2, 3] 

print("Tipe data angka_int:", type(angka_int))
print("Tipe data angka_float:", type(angka_float))
print("Tipe data teks_str:", type(teks_str))
print("Tipe data daftar_list:", type(daftar_list))


# list dan manipulasi
belanja = ["beras", "minyak", "telur"]


belanja.append("gula")
belanja.append("kopi")

print("Daftar belanja:")
for item in belanja:
    print("-", item)

#   dictionary
    harga = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}
    

    total = sum(harga.values())

print("Harga belanjaan:", harga)
print("Total harga belanjaan: Rp", total)



# fungsi
def hitung_lingkaran(r):
    luas = math.pi * r * r
    keliling = 2 * math.pi * r
    return luas, keliling


jari_jari = 7
luas, keliling = hitung_lingkaran(jari_jari)
print(f"Lingkaran dengan jari-jari {jari_jari}")
print("Luas:", luas)
print("Keliling:", keliling)

# pecabangan

usia = int(input("Masukkan usia: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")
