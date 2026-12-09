#sistem pengambilan keputusan untuk pemilihan peringkat penerimaan beasiswa (Muhammad Dede Yusuf Firdaus)
#1. data siswa
siswa = [
    {"nama": "Citra", "disiplin": 95, "kerjasama": 88,
     "motivasi": 90, "tanggung_jawab": 92, "spiritual": 95},
    {"nama": "Eka", "disiplin": 88, "kerjasama": 92,
     "motivasi": 88, "tanggung_jawab": 90, "spiritual": 92},
    {"nama": "Andi", "disiplin": 85, "kerjasama": 90,
     "motivasi": 80, "tanggung_jawab": 88, "spiritual": 90},
    {"nama": "Budi", "disiplin": 90, "kerjasama": 85,
     "motivasi": 75, "tanggung_jawab": 80, "spiritual": 85},
    {"nama": "Dedi", "disiplin": 80, "kerjasama": 75,
     "motivasi": 85, "tanggung_jawab": 78, "spiritual": 80}
]

# 2. MENENTUKAN BOBOT KRITERIA
bobot = {
    "disiplin": 0.20,
    "kerjasama": 0.20,
    "motivasi": 0.25,
    "tanggung_jawab": 0.20,
    "spiritual": 0.15
}

# 3. MENGHITUNG NILAI AKHIR
for data in siswa:

    nilai_akhir = (
        data["disiplin"] * bobot["disiplin"] +
        data["kerjasama"] * bobot["kerjasama"] +
        data["motivasi"] * bobot["motivasi"] +
        data["tanggung_jawab"] * bobot["tanggung_jawab"] +
        data["spiritual"] * bobot["spiritual"]
    )

    data["nilai_akhir"] = nilai_akhir

# 4. MENGURUTKAN BERDASARKAN NILAI TERTINGGI
siswa.sort(
    key=lambda x: x["nilai_akhir"],
    reverse=True
)

# 5. MENENTUKAN PERINGKAT
for nomor, data in enumerate(siswa, start=1):
    data["peringkat"] = nomor

# 6. MENAMPILKAN HASIL
print("=" * 100)
print(" HASIL PEMILIHAN PERINGKAT PENERIMAAN BEASISWA")
print("=" * 100)
print(
    f"{'Nama':^12}"
    f"{'Disiplin':^12}"
    f"{'Kerjasama':^12}"
    f"{'Motivasi':^12}"
    f"{'Tanggung Jawab':^18}"
    f"{'Spiritual':^12}"
    f"{'Nilai Akhir':^13}"
    f"{'Rank':^5}"
)
print("=" * 100)
for data in siswa:
    print(
        f"{data['nama']:^12}"
        f"{data['disiplin']:^12}"
        f"{data['kerjasama']:^12}"
        f"{data['motivasi']:^12}"
        f"{data['tanggung_jawab']:^18}"
        f"{data['spiritual']:^12}"
        f"{data['nilai_akhir']:^13.2f}"
        f"{data['peringkat']:^5}"
    )
print("=" * 100)

# 7. MENAMPILKAN PENERIMA BEASISWA TERBAIK
terbaik = siswa[0]
print("\nPENERIMA BEASISWA TERBAIK:")
print("Nama :", terbaik["nama"])
print("Nilai Akhir:", terbaik["nilai_akhir"])
print("Peringkat :", terbaik["peringkat"])