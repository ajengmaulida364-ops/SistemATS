
import pandas as pd
from pathlib import Path

# Persiapan lokasi file
BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "dataset" / "JUMLAH ANAK TIDAK SEKOLAH_2025.csv"

OUTPUT_DIR = BASE_DIR / "hasil_proses"
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Data Collection
# Mengumpulkan dataset yang dibutuhkan untuk penelitian.
print("\n1. DATA COLLECTION")

data = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")

print("Dataset berhasil dikumpulkan.")
print("Jumlah data awal :", len(data))
print("Jumlah atribut   :", len(data.columns))

# 2. Data Understanding
# Memahami isi, atribut, dan struktur dataset.
print("\n2. DATA UNDERSTANDING")

print("\nInformasi dataset:")
data.info()

print("\nNama atribut:")
print(data.columns.tolist())

print("\nLima data pertama:")
print(data.head())

print("\nStatistik deskriptif:")
print(data.describe(include="all"))

# 3. Data Selection
# Memilih data tahun 2025 periode Oktober.
print("\n3. DATA SELECTION")

data["Tahun"] = pd.to_numeric(data["Tahun"], errors="coerce")
data["Periode"] = pd.to_numeric(
    data["Periode"].astype(str).str.extract(r"(\d+)")[0],
    errors="coerce"
)

data_terpilih = data[
    (data["Tahun"] == 2025) &
    (data["Periode"] == 10)
].copy()

print("Periode yang dipilih : Oktober 2025")
print("Jumlah data terpilih :", len(data_terpilih))
print("Jumlah kecamatan     :", data_terpilih["Wilayah"].nunique())

# 4. Data Preparation
# Memilih atribut yang akan digunakan dan menyederhanakan namanya.
print("\n4. DATA PREPARATION")

kolom_digunakan = [
    "Wilayah",
    "Drop Out (DO)",
    "Lulus Tidak Melanjutkan (LTM)",
    "BPB (Belum Pernah Bersekolah)"
]

data_terpilih = data_terpilih[kolom_digunakan].copy()

data_terpilih = data_terpilih.rename(
    columns={
        "Drop Out (DO)": "DO",
        "Lulus Tidak Melanjutkan (LTM)": "LTM",
        "BPB (Belum Pernah Bersekolah)": "BPB"
    }
)

print("Atribut yang digunakan:")
print(data_terpilih.columns.tolist())

# 5. Data Preprocessing
# Mengubah tipe data, menangani missing value dan duplikat,
# serta menghitung Total ATS.
print("\n5. DATA PREPROCESSING")

fitur = ["DO", "LTM", "BPB"]

for kolom in fitur:
    data_terpilih[kolom] = pd.to_numeric(
        data_terpilih[kolom],
        errors="coerce"
    )

missing_sebelum = data_terpilih.isnull().sum().sum()

data_terpilih = data_terpilih.dropna(
    subset=["Wilayah"] + fitur
)

jumlah_duplikat = data_terpilih.duplicated(
    subset=["Wilayah"]
).sum()

data_terpilih = data_terpilih.drop_duplicates(
    subset=["Wilayah"],
    keep="last"
)

data_terpilih["Total_ATS"] = data_terpilih[fitur].sum(axis=1)

print("Missing value ditemukan :", missing_sebelum)
print("Data duplikat ditemukan :", jumlah_duplikat)
print("Jumlah data akhir       :", len(data_terpilih))

if len(data_terpilih) != 25:
    raise ValueError("Jumlah data akhir tidak sesuai, seharusnya 25 kecamatan.")

# 6. Data Transformation
# Menyiapkan atribut sesuai kebutuhan algoritma K-Means.
print("\n6. DATA TRANSFORMATION")

data_model = data_terpilih[
    ["Wilayah", "DO", "LTM", "BPB", "Total_ATS"]
].copy()

print("Atribut clustering :", fitur)
print("Normalisasi        : Tidak dilakukan")
print("Jumlah data model  :", len(data_model))

# 7. Menyimpan hasil persiapan data.
OUTPUT_PATH = OUTPUT_DIR / "data_ats_oktober_2025_siap_model.csv"

data_model.to_csv(OUTPUT_PATH, index=False)

print("\nData berhasil disimpan:", OUTPUT_PATH)
print("\nPROSES PERSIAPAN DATA SELESAI.")