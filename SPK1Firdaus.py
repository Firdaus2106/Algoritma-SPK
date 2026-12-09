#sistem pengambilan keputusan untuk memilih karyawan terbaik (muhammad dede firdaus)
#1. data karyawan
karyawan = [
    {"nama": "Citra", "disiplin": 95, "kinerja": 95,
     "tanggung_jawab": 90, "kerja_sama": 85},
    {"nama": "Eka", "disiplin": 85, "kinerja": 90,
     "tanggung_jawab": 95, "kerja_sama": 95},
    {"nama": "Andi", "disiplin": 85, "kinerja": 90,
     "tanggung_jawab": 80, "kerja_sama": 85},
    {"nama": "Budi", "disiplin": 90, "kinerja": 80,
     "tanggung_jawab": 85, "kerja_sama": 90},
    {"nama": "Dedi", "disiplin": 80, "kinerja": 85,
     "tanggung_jawab": 90, "kerja_sama": 80}
]

# 2. MENENTUKAN BOBOT KRITERIA
bobot = {
    "disiplin": 0.25,
    "kinerja": 0.35,
    "tanggung_jawab": 0.25,
    "kerja_sama": 0.15
}

# 3. MENGHITUNG NILAI AKHIR
for data in karyawan:

    nilai_akhir = (
        data["disiplin"] * bobot["disiplin"] +
        data["kinerja"] * bobot["kinerja"] +
        data["tanggung_jawab"] * bobot["tanggung_jawab"] +
        data["kerja_sama"] * bobot["kerja_sama"]
    )

    data["nilai_akhir"] = nilai_akhir

# 4. MENGURUTKAN BERDASARKAN NILAI TERTINGGI
karyawan.sort(
    key=lambda x: x["nilai_akhir"],
    reverse=True
)

# 5. MENENTUKAN PERINGKAT
for nomor, data in enumerate(karyawan, start=1):
    data["peringkat"] = nomor

# 6. MENAMPILKAN HASIL
print("=" * 90)
print(" HASIL PEMILIHAN KARYAWAN TERBAIK")
print("=" * 90)
print(
    f"{'Nama':^12}"
    f"{'Disiplin':^12}"
    f"{'Kinerja':^12}"
    f"{'Tanggung Jawab':^18}"
    f"{'Kerja Sama':^13}"
    f"{'Nilai Akhir':^13}"
    f"{'Rank':^5}"
)
print("=" * 90)
for data in karyawan:
    print(
        f"{data['nama']:^12}"
        f"{data['disiplin']:^12}"
        f"{data['kinerja']:^12}"
        f"{data['tanggung_jawab']:^18}"
        f"{data['kerja_sama']:^13}"
        f"{data['nilai_akhir']:^13.2f}"
        f"{data['peringkat']:^5}"
    )
print("=" * 90)

# 7. MENAMPILKAN KARYAWAN TERBAIK
terbaik = karyawan[0]
print("\nKARYAWAN TERBAIK:")
print("Nama :", terbaik["nama"])
print("Nilai Akhir:", terbaik["nilai_akhir"])
print("Peringkat :", terbaik["peringkat"])