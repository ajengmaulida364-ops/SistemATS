import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Membaca hasil clustering
data = pd.read_csv(
    "hasil_proses/hasil_clustering_k3.csv"
)

# 2. Membuat folder visualisasi
os.makedirs("hasil_proses", exist_ok=True)

# 3. Visualisasi persebaran cluster
plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=data,
    x="DO",
    y="BPB",
    hue="Kategori",
    style="Kategori",
    s=100
)

for _, baris in data.iterrows():
    plt.annotate(
        baris["Wilayah"],
        (baris["DO"], baris["BPB"]),
        fontsize=7,
        xytext=(4, 4),
        textcoords="offset points"
    )

plt.title("Visualisasi Clustering Anak Tidak Sekolah")
plt.xlabel("Jumlah Drop Out (DO)")
plt.ylabel("Jumlah Belum Pernah Bersekolah (BPB)")
plt.legend(title="Kategori Prioritas")
plt.tight_layout()

plt.savefig(
    "hasil_proses/visualisasi_clustering.png",
    dpi=300
)

plt.show()

# 4. Visualisasi jumlah kecamatan setiap cluster
jumlah_cluster = data["Kategori"].value_counts()

plt.figure(figsize=(8, 5))

jumlah_cluster.plot(
    kind="bar",
    rot=0
)

plt.title("Jumlah Kecamatan Berdasarkan Prioritas")
plt.xlabel("Kategori Prioritas")
plt.ylabel("Jumlah Kecamatan")
plt.tight_layout()

plt.savefig(
    "hasil_proses/jumlah_kecamatan_cluster.png",
    dpi=300
)

plt.show()

print("\nVisualisasi berhasil disimpan.")
