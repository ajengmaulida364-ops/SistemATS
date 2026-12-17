# Mengimpor Flask untuk membuat aplikasi web
# render_template untuk menampilkan halaman HTML
# request untuk mengambil input dari pengguna
# send_file untuk mengirim file hasil download
from flask import Flask, render_template, request, send_file

# Mengimpor Pandas untuk membaca dan mengolah data
import pandas as pd

# Mengimpor OS untuk mengatur lokasi file
import os

# Mengimpor BytesIO untuk membuat file Excel sementara di memori
from io import BytesIO


# Membuat objek aplikasi Flask
app = Flask(__name__)

# Menampilkan lokasi folder utama aplikasi
print("\nLOKASI APLIKASI:", app.root_path)

# Menampilkan lokasi folder template HTML
print("LOKASI TEMPLATE:", app.template_folder)

# Menampilkan lokasi lengkap file index.html
print(
    "FILE HTML:",
    os.path.abspath(
        os.path.join(app.root_path, "templates", "index.html")
    )
)


# 1. MEMBACA HASIL CLUSTERING

# Menentukan lokasi file hasil clustering K-Means
DATA_PATH = os.path.join(
    "hasil_proses",
    "hasil_clustering_k3.csv"
)

# Membaca file CSV menggunakan Pandas
# Data hasil clustering disimpan dalam variabel data
data = pd.read_csv(DATA_PATH)


# 2. MENYIAPKAN RINGKASAN CLUSTER

# Membuat fungsi untuk menghitung ringkasan setiap cluster
def buat_ringkasan():

    # Mengelompokkan data berdasarkan nomor cluster
    # Kemudian menghitung jumlah kecamatan,
    # rata-rata setiap atribut, rata-rata total ATS,
    # dan jumlah keseluruhan ATS
    ringkasan = data.groupby("Cluster").agg(
        Jumlah_Kecamatan=("Wilayah", "count"),
        Rata_DO=("DO", "mean"),
        Rata_LTM=("LTM", "mean"),
        Rata_BPB=("BPB", "mean"),
        Rata_Total_ATS=("Total_ATS", "mean"),
        Total_ATS=("Total_ATS", "sum")
    ).round(2).reset_index()

    # Mengembalikan hasil ringkasan
    return ringkasan


# 3. MENAMPILKAN HALAMAN DASHBOARD

# Membuat route atau alamat utama aplikasi
# Ketika pengguna membuka halaman utama (/),
# fungsi index akan dijalankan
@app.route("/")
def index():

    # Mengambil kata kunci pencarian dari URL
    keyword = request.args.get("keyword", "").strip()

    # Mengambil pilihan kategori dari URL
    kategori = request.args.get("kategori", "").strip()

    # Membuat salinan data agar data utama tidak berubah
    hasil = data.copy()

    # Jika pengguna memasukkan kata kunci,
    # sistem mencari nama kecamatan yang sesuai
    if keyword:
        hasil = hasil[
            hasil["Wilayah"].str.contains(
                keyword,
                case=False,  # Pencarian tidak membedakan huruf besar/kecil
                na=False     # Menghindari error jika ada nilai kosong
            )
        ]

    # Jika pengguna memilih kategori,
    # sistem hanya menampilkan data dengan kategori tersebut
    if kategori:
        hasil = hasil[hasil["Kategori"] == kategori]

    # Memanggil fungsi untuk membuat ringkasan cluster
    ringkasan = buat_ringkasan()

    # Membuat label untuk grafik jumlah kecamatan
    labels_cluster = [
        f"Cluster {int(x)}"
        for x in ringkasan["Cluster"]
    ]

    # Mengambil jumlah kecamatan pada setiap cluster
    # untuk ditampilkan dalam grafik
    jumlah_cluster = ringkasan[
        "Jumlah_Kecamatan"
    ].tolist()

    # Mengambil nilai rata-rata total ATS setiap cluster
    # untuk ditampilkan dalam grafik
    rata_ats = ringkasan[
        "Rata_Total_ATS"
    ].tolist()

    # Mengubah ringkasan menjadi format dictionary
    # agar mudah dikirim ke halaman HTML
    karakteristik = ringkasan.to_dict(
        orient="records"
    )

    # Mengirim data dan hasil perhitungan ke index.html
    return render_template(
        "index.html",

        # Data kecamatan yang sudah melalui pencarian/filter
        data=hasil.to_dict(orient="records"),

        # Mengirim kata kunci pencarian
        keyword=keyword,

        # Mengirim kategori yang dipilih
        kategori=kategori,

        # Mengirim jumlah seluruh kecamatan
        total=len(data),

        # Menghitung jumlah kecamatan di cluster 1
        jumlah_rendah=int((data["Cluster"] == 1).sum()),

        # Menghitung jumlah kecamatan di cluster 2
        jumlah_sedang=int((data["Cluster"] == 2).sum()),

        # Menghitung jumlah kecamatan di cluster 3
        jumlah_tinggi=int((data["Cluster"] == 3).sum()),

        # Mengirim label dan nilai untuk grafik
        labels_cluster=labels_cluster,
        jumlah_cluster=jumlah_cluster,
        rata_ats=rata_ats,

        # Mengirim karakteristik setiap cluster
        karakteristik=karakteristik
    )


# 4. FITUR DOWNLOAD HASIL CLUSTERING KE EXCEL

# Membuat route khusus untuk mengunduh file
# Ketika pengguna membuka alamat /download,
# fungsi download_excel akan dijalankan
@app.route("/download")
def download_excel():

    # Membuat file sementara di memori
    output = BytesIO()

    # Membuat file Excel dengan Pandas
    # Menggunakan openpyxl sebagai mesin penulisan Excel
    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        # Menulis data hasil clustering ke sheet pertama
        data.to_excel(
            writer,
            sheet_name="Hasil Clustering",
            index=False
        )

        # Menulis ringkasan cluster ke sheet kedua
        buat_ringkasan().to_excel(
            writer,
            sheet_name="Ringkasan Cluster",
            index=False
        )

    # Mengembalikan posisi pembacaan file ke awal
    output.seek(0)

    # Mengirim file Excel kepada pengguna untuk diunduh
    return send_file(
        output,
        as_attachment=True,
        download_name="Hasil_Clustering_ATS_Banyuwangi.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )


# Menjalankan aplikasi jika file app.py dijalankan langsung
if __name__ == "__main__":

    # Menjalankan server Flask dalam mode debug
    # debug=True membantu menampilkan error saat pengembangan
    app.run(debug=True)
