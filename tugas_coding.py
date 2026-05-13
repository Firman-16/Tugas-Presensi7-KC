# ==========================================================
# PROGRAM MONITORING DATA MAHASISWA
# ==========================================================

# Data Mahasiswa (Sudah termasuk data baru)
daftar_mahasiswa = [
    {"nama": "Andi", "kehadiran": "Tinggi", "tugas": "Lengkap", "nilai": 85},
    {"nama": "Budi", "kehadiran": "Rendah", "tugas": "Tidak Lengkap", "nilai": 40},
    {"nama": "Citra", "kehadiran": "Tinggi", "tugas": "Tidak Lengkap", "nilai": 70},
    {"nama": "Deni", "kehadiran": "Rendah", "tugas": "Lengkap", "nilai": 55},
    {"nama": "Firman", "kehadiran": "Tinggi", "tugas": "Lengkap", "nilai": 95} # Data Baru
]

print("="*55)
print("       SISTEM MONITORING AKADEMIK MAHASISWA")
print("="*55)

# Menampilkan seluruh data mahasiswa menggunakan perulangan
for mhs in daftar_mahasiswa:
    
    # status otomatis berdasarkan aturan keputusan 
    # Aturan: Status "Aktif" jika kehadiran tinggi, jika tidak maka "Tidak Aktif"
    if mhs["kehadiran"] == "Tinggi":
        status = "Aktif"
    else:
        status = "Tidak Aktif"

    # Pengecekan tambahan untuk kategori Mahasiswa Disiplin
    keterangan = "Perlu Bimbingan"
    if mhs["tugas"] == "Lengkap" and mhs["kehadiran"] == "Tinggi":
        keterangan = "Mahasiswa Disiplin"
    
    # Fitur Tambahan: Penentuan Predikat Berdasarkan Nilai
    if mhs["nilai"] >= 80:
        predikat = "Sangat Memuaskan"
    elif mhs["nilai"] >= 60:
        predikat = "Cukup"
    else:
        predikat = "Perlu Perbaikan"

    # Tampilan/Program dikreasikan sendiri agar rapi
    print(f"Nama       : {mhs['nama']}")
    print(f"Presensi   : {mhs['kehadiran']}")
    print(f"Tugas      : {mhs['tugas']}")
    print(f"Status     : {status}")
    print(f"Keterangan : {keterangan}")
    print(f"Predikat   : {predikat}")
    print("-" * 35)

print("Semua data telah berhasil diproses.")