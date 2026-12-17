import pandas as pd
import joblib
from sklearn.cluster import KMeans

# 1. Membaca data hasil persiapan
# Mengambil data yang sudah melalui proses preprocessing.
data = pd.read_csv(
    "hasil_proses/data_ats_oktober_2025_siap_model.csv"
)

fitur = ["DO", "LTM", "BPB"]
X = data[fitur]

# 2. Menentukan centroid awal sesuai perhitungan Excel.

# Metode K-Means dipilih karena penelitian ini bertujuan
# mengelompokkan 25 kecamatan berdasarkan kemiripan
# karakteristik jumlah Anak Tidak Sekolah (ATS).
# K-Means sesuai digunakan karena dapat mengelompokkan
# data numerik tanpa membutuhkan label kategori sebelumnya.
# Hasil pengelompokan digunakan untuk membantu menentukan
# tingkat prioritas penanganan ATS.

# K=3 dipilih karena penelitian ini bertujuan
# mengelompokkan kecamatan menjadi tiga tingkat prioritas,
# yaitu prioritas rendah, sedang, dan tinggi.
# Pembagian ini memudahkan interpretasi hasil clustering
# untuk membantu menentukan wilayah yang perlu diperhatikan.

# C1 = Pesanggaran, C2 = Rogojampi, C3 = Wongsorejo.
centroid_awal = data.loc[
    data["Wilayah"].isin(["Pesanggaran", "Rogojampi", "Wongsorejo"]),
    fitur
].to_numpy()

# Membuat model K-Means dengan centroid awal yang sudah ditentukan.
model = KMeans(
    n_clusters=3,
    init=centroid_awal,
    n_init=1,
    random_state=1
)

# 3. Melakukan clustering berdasarkan jarak Euclidean
# setiap kecamatan terhadap centroid.
data["Cluster_Asli"] = model.fit_predict(X)

# 4. Mengurutkan cluster berdasarkan rata-rata Total ATS.
# Cluster diurutkan dari rata-rata terendah hingga tertinggi.
rata_rata_cluster = data.groupby("Cluster_Asli")["Total_ATS"].mean()

urutan_cluster = rata_rata_cluster.sort_values().index.tolist()

pemetaan_cluster = {
    cluster_asli: nomor_baru
    for nomor_baru, cluster_asli in enumerate(urutan_cluster, start=1)
}

data["Cluster"] = data["Cluster_Asli"].map(pemetaan_cluster)
data["Kategori"] = data["Cluster"].map({
    1: "Prioritas Rendah",
    2: "Prioritas Sedang",
    3: "Prioritas Tinggi"
})

# 5. Menampilkan hasil clustering.
print("\nHASIL CLUSTERING K-MEANS")
print(data[["Wilayah", "DO", "LTM", "BPB", "Total_ATS", "Cluster", "Kategori"]])

# 6. Menampilkan ringkasan cluster.
print("\nRINGKASAN CLUSTER")
ringkasan = data.groupby("Cluster").agg(
    Jumlah_Kecamatan=("Wilayah", "count"),
    Rata_Rata_ATS=("Total_ATS", "mean"),
    Total_ATS=("Total_ATS", "sum")
)

print(ringkasan)

# 7. Menyimpan hasil clustering dan model.
data.to_csv(
    "hasil_proses/hasil_clustering_k3.csv",
    index=False
)

joblib.dump(
    model,
    "hasil_proses/model_kmeans_k3.pkl"
)

joblib.dump(
    pemetaan_cluster,
    "hasil_proses/pemetaan_cluster.pkl"
)

print("\nHasil clustering berhasil disimpan.")
