import pandas as pd

# 1. Membaca hasil clustering
data = pd.read_csv(
    "hasil_proses/hasil_clustering_k3.csv"
)

# 2. Membuat ringkasan setiap cluster
ringkasan = data.groupby("Cluster").agg(
    Jumlah_Kecamatan=("Wilayah", "count"),
    Rata_DO=("DO", "mean"),
    Rata_LTM=("LTM", "mean"),
    Rata_BPB=("BPB", "mean"),
    Rata_Total_ATS=("Total_ATS", "mean"),
    Total_ATS=("Total_ATS", "sum")
).round(2)

print("\nINTERPRETASI KARAKTERISTIK CLUSTER")
print(ringkasan.to_string())

# 3. Menampilkan kecamatan berdasarkan prioritas
for cluster in sorted(data["Cluster"].unique()):
    kelompok = data[data["Cluster"] == cluster]

    kategori = kelompok["Kategori"].iloc[0]

    print(f"\nCLUSTER {cluster} - {kategori.upper()}")

    for wilayah in kelompok["Wilayah"]:
        print("-", wilayah)

# 4. Menyimpan ringkasan
ringkasan.to_csv(
    "hasil_proses/ringkasan_cluster.csv"
)

print("\nHasil interpretasi berhasil disimpan.")
