import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Menentukan lokasi data
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "hasil_proses"

# Membaca data hasil preprocessing
data = pd.read_csv(
    OUTPUT_DIR / "data_ats_oktober_2025_siap_model.csv"
)

# Memilih atribut clustering
fitur = ["DO", "LTM", "BPB"]
X = data[fitur]

# Menyiapkan tempat penyimpanan hasil evaluasi
hasil = []

# Menguji jumlah cluster K=2 sampai K=6
for k in range(2, 7):

    model = KMeans(
        n_clusters=k,
        init="k-means++",
        n_init=10,
        random_state=1
    )

    # Melakukan clustering
    label = model.fit_predict(X)

    # Menghitung evaluasi
    sse = model.inertia_
    silhouette = silhouette_score(X, label)

    hasil.append({
        "K": k,
        "SSE": sse,
        "Silhouette Score": silhouette
    })

    print(f"K={k}")
    print(f"SSE: {sse:.4f}")
    print(f"Silhouette Score: {silhouette:.4f}")
    print("-------------------------")

# Membuat tabel hasil evaluasi
evaluasi = pd.DataFrame(hasil)

print("\nPERBANDINGAN K OPTIMAL")
print(evaluasi)

# Menyimpan hasil evaluasi
evaluasi.to_csv(
    OUTPUT_DIR / "perbandingan_k_optimal.csv",
    index=False
)

# Membuat grafik Elbow Method
plt.figure(figsize=(8, 5))
plt.plot(evaluasi["K"], evaluasi["SSE"], marker="o")
plt.title("Elbow Method")
plt.xlabel("Jumlah Cluster (K)")
plt.ylabel("SSE")
plt.xticks(range(2, 7))
plt.grid(True)
plt.savefig(OUTPUT_DIR / "grafik_elbow.png")
plt.show()

# Membuat grafik Silhouette Score
plt.figure(figsize=(8, 5))
plt.plot(
    evaluasi["K"],
    evaluasi["Silhouette Score"],
    marker="o"
)
plt.title("Silhouette Score")
plt.xlabel("Jumlah Cluster (K)")
plt.ylabel("Silhouette Score")
plt.xticks(range(2, 7))
plt.grid(True)
plt.savefig(OUTPUT_DIR / "grafik_silhouette.png")
plt.show()