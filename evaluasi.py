# Mengimpor Pandas untuk membaca dan mengolah data
# Evaluasi dilakukan menggunakan dua metrik. 
# Pertama, Silhouette Score untuk mengukur kualitas pemisahan antarcluster. 
# Kedua, SSE untuk mengukur kekompakan data terhadap centroid. 
# Dari model K=3, diperoleh Silhouette Score sebesar 0,3534 dan SSE sebesar 65.845,8214.
import pandas as pd

# Mengimpor Joblib untuk membaca model K-Means yang disimpan
import joblib

# Mengimpor Path untuk mengatur lokasi file
from pathlib import Path

# Mengimpor silhouette_score untuk menghitung kualitas clustering
from sklearn.metrics import silhouette_score


# Menentukan lokasi folder utama program
BASE_DIR = Path(__file__).resolve().parent

# Menentukan folder tempat hasil proses disimpan
OUTPUT_DIR = BASE_DIR / "hasil_proses"


# 1. MEMBACA HASIL CLUSTERING DAN MODEL
# Membaca file CSV yang berisi hasil clustering K=3
data = pd.read_csv(OUTPUT_DIR / "hasil_clustering_k3.csv")

# Membaca model K-Means yang sudah disimpan sebelumnya
model = joblib.load(OUTPUT_DIR / "model_kmeans_k3.pkl")

# Menentukan tiga atribut yang digunakan dalam clustering
fitur = ["DO", "LTM", "BPB"]

# Mengambil data dari ketiga atribut tersebut
X = data[fitur]


# 2. MENGHITUNG SILHOUETTE SCORE

# Mengukur seberapa dekat data dengan cluster sendiri
# dibandingkan dengan cluster lainnya
silhouette = silhouette_score(X, data["Cluster_Asli"])


# 3. MENGAMBIL NILAI SSE

# Mengambil nilai inertia dari model K-Means
# Inertia merupakan jumlah kuadrat jarak setiap data
# terhadap centroid pada cluster masing-masing
sse = model.inertia_


# 4. MENAMPILKAN HASIL EVALUASI

# Menampilkan judul evaluasi
print("\nEVALUASI MODEL K-MEANS K=3")
print("--------------------------------")

# Menampilkan nilai Silhouette Score dengan 4 angka desimal
print(f"Silhouette Score : {silhouette:.4f}")

# Menampilkan nilai SSE dengan 4 angka desimal
print(f"SSE              : {sse:.4f}")


# 5. MENYIMPAN HASIL EVALUASI

# Membuat tabel hasil evaluasi
hasil_evaluasi = pd.DataFrame({
    "Metode Evaluasi": ["Silhouette Score", "SSE"],
    "Nilai": [silhouette, sse]
})

# Menyimpan tabel evaluasi dalam format CSV
hasil_evaluasi.to_csv(
    OUTPUT_DIR / "evaluasi_k3.csv",
    index=False
)

# Menampilkan pesan bahwa penyimpanan berhasil
print("\nHasil evaluasi berhasil disimpan.")
