# ==================================================
# SISTEM PAKAR DIAGNOSIS PENYAKIT TANAMAN
# METODE FORWARD CHAINING
# ==================================================

print("+--------------------------------------------------+")
print("|     Selamat Datang di Program Sistem Pakar       |")
print("|   Diagnosa Penyakit Tanaman Berbasis Gejala      |")
print("|          Metode Forward Chaining                 |")
print("+--------------------------------------------------+\n")

# ==================================================
# BASIS PENGETAHUAN (GEJALA)
# ==================================================
gejala = {
    "G1": "Daun menguning",
    "G2": "Daun bercak coklat",
    "G3": "Daun layu",
    "G4": "Akar membusuk",
    "G5": "Batang membusuk",
    "G6": "Daun berlubang",
    "G7": "Terdapat jamur putih",
    "G8": "Pertumbuhan terhambat",
    "G9": "Daun menggulung",
    "G10": "Tanaman mati mendadak",
    "G11": "Daun berwarna mosaik",
    "G12": "Permukaan daun bertepung"
}

# ==================================================
# BASIS ATURAN (RULE BASE)
# ==================================================
rules = [
    {"if": ["G1", "G2", "G6"], "then": "Hawar Daun"},
    {"if": ["G2", "G6", "G12"], "then": "Bercak Daun"},
    {"if": ["G3", "G4", "G10"], "then": "Busuk Akar"},
    {"if": ["G3", "G8", "G10"], "then": "Layu Fusarium"},
    {"if": ["G1", "G2", "G12"], "then": "Karat Daun"},
    {"if": ["G2", "G6", "G8"], "then": "Antraknosa"},
    {"if": ["G1", "G9", "G11"], "then": "Virus Kuning"},
    {"if": ["G7", "G12", "G8"], "then": "Embun Tepung"},
    {"if": ["G5", "G4", "G10"], "then": "Busuk Batang"},
    {"if": ["G9", "G11", "G8"], "then": "Mozaik"}
]

# ==================================================
# INPUT GEJALA (FAKTA) - YES / NO SAJA
# ==================================================
print("=== SISTEM PAKAR DIAGNOSIS PENYAKIT TANAMAN ===")
print("Jawab pertanyaan berikut dengan yes atau no\n")

fakta = []

for kode, deskripsi in gejala.items():
    while True:
        jawaban = input(f"Apakah tanaman mengalami {deskripsi}? (yes/no): ").lower()
        if jawaban == "yes":
            fakta.append(kode)
            break
        elif jawaban == "no":
            break
        else:
            print("Input tidak valid! Harap masukkan 'yes' atau 'no'.")

# ==================================================
# PROSES FORWARD CHAINING
# ==================================================
hasil = []

for rule in rules:
    kondisi_terpenuhi = True
    for kondisi in rule["if"]:
        if kondisi not in fakta:
            kondisi_terpenuhi = False
            break
    if kondisi_terpenuhi:
        hasil.append(rule["then"])

# ==================================================
# OUTPUT HASIL DIAGNOSIS
# ==================================================
print("\n+==================================================+")
print("|                 HASIL DIAGNOSIS                 |")
print("+==================================================+")

if hasil:
    print("| Status : DIAGNOSIS DITEMUKAN                    |")
    print("+--------------------------------------------------+")
    print("| Penyakit yang terdeteksi:                       |")
    for i, penyakit in enumerate(hasil, start=1):
        print(f"|  {i}. {penyakit:<43}|")
else:
    print("| Status : DIAGNOSIS TIDAK DITEMUKAN               |")
    print("+--------------------------------------------------+")
    print("| Penyakit tidak dapat ditentukan berdasarkan     |")
    print("| gejala yang diberikan.                          |")

print("+==================================================+")
print("| Terima kasih! Program selesai.                  |")
print("+==================================================+")