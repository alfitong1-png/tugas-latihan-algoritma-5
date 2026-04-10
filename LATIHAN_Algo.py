nama = ["Asep", "Budi", "Cecep"]
nim = ["10121001", "10121002", "10121003"]
mata_kuliah = ["MK1", "MK2", "MK3", "MK4"]

nilai = [
    [50, 70, 40, 80], # Nilai Asep
    [78, 78, 80, 65], # Nilai Budi
    [57, 88, 67, 69]  # Nilai Cecep
]

rata_tertinggi = -1
mhs_terpintar = ""

for i in range(len(nama)):
    
    total_nilai_mhs = sum(nilai[i])
    rata_rata = total_nilai_mhs / len(mata_kuliah)
    
    if rata_rata > rata_tertinggi:
        rata_tertinggi = rata_rata
        mhs_terpintar = nama[i]


rata_mk_terendah = 999
mk_terendah = ""

for j in range(len(mata_kuliah)):
    total_nilai_mk = 0
    
    for i in range(len(nama)):
        total_nilai_mk += nilai[i][j]
    
    rata_rata_mk = total_nilai_mk / len(nama)
    
    if rata_rata_mk < rata_mk_terendah:
        rata_mk_terendah = rata_rata_mk
        mk_terendah = mata_kuliah[j]

print(f"Mahasiswa Terpintar : {mhs_terpintar} (Nilai: {rata_tertinggi:.2f})")
print(f"Mata Kuliah Nilai Terkecil : {mk_terendah} (Nilai: {rata_mk_terendah:.2f})")