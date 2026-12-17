# SISTEM PENDUKUNG KEPUTUSAN PENENTUAN PRIORITAS PENANGANAN ANAK TIDAK SEKOLAH DI KABUPATEN BANYUWANGI MENGGUNAKAN METODE K-MEANS

## 1. Deskripsi Proyek

Proyek ini merupakan Sistem Pendukung Keputusan (SPK) yang digunakan untuk mengelompokkan kecamatan di Kabupaten Banyuwangi berdasarkan jumlah Anak Tidak Sekolah (ATS).

Pengelompokan dilakukan menggunakan metode K-Means dengan tiga atribut, yaitu:
- DO (Drop Out)
- LTM
- BPB

Hasil pengelompokan dibagi menjadi tiga kategori prioritas:
1. Prioritas Rendah
2. Prioritas Sedang
3. Prioritas Tinggi

Sistem ini diharapkan dapat membantu memberikan informasi mengenai kecamatan yang perlu mendapatkan perhatian lebih dalam penanganan Anak Tidak Sekolah.

## 2. Alasan Pemilihan Metode K-Means

Metode K-Means dipilih karena penelitian ini bertujuan mengelompokkan data kecamatan berdasarkan kemiripan karakteristik jumlah Anak Tidak Sekolah.

K-Means termasuk metode clustering yang dapat mengelompokkan data numerik tanpa membutuhkan label kategori sebelumnya.

Alasan penggunaan K-Means:
- Sesuai untuk mengelompokkan data numerik.
- Dapat mengelompokkan kecamatan berdasarkan kemiripan karakteristik.
- Proses perhitungannya relatif sederhana dan mudah diterapkan.
- Hasil pengelompokan dapat digunakan untuk mengidentifikasi kelompok prioritas penanganan ATS.

### Mengapa Menggunakan K=3?

Jumlah cluster sebanyak tiga dipilih berdasarkan tujuan penelitian untuk membentuk tiga tingkat prioritas, yaitu:
- Cluster 1: Prioritas Rendah.
- Cluster 2: Prioritas Sedang.
- Cluster 3: Prioritas Tinggi.

Pembagian tersebut memudahkan interpretasi hasil pengelompokan.

### Alasan Pemilihan Centroid Awal

Centroid awal ditentukan berdasarkan perhitungan yang telah dilakukan pada Excel, yaitu:
- C1: Pesanggaran.
- C2: Rogojampi.
- C3: Wongsorejo.

Penentuan centroid tersebut dilakukan agar proses perhitungan pada Python mengikuti perhitungan yang telah disusun sebelumnya di Excel.

## 3. Dataset yang Digunakan

Dataset yang digunakan adalah **JUMLAH ANAK TIDAK SEKOLAH_2025.csv** yang diperoleh dari Banyuwangi Satu Data.

Informasi dataset:
- Tahun: 2025.
- Periode pengamatan: Oktober 2025.
- Jumlah kecamatan: 25.
- Jumlah data awal: 300 baris.
- Jumlah kolom awal: 8 kolom.

### Atribut Penelitian

| Atribut | Keterangan |
|---|---|
| Wilayah | Nama kecamatan |
| DO | Jumlah anak kategori Drop Out |
| LTM | Jumlah anak kategori LTM |
| BPB | Jumlah anak kategori BPB |
| Total ATS | Jumlah keseluruhan ATS |

Total ATS diperoleh dari penjumlahan DO, LTM, dan BPB.

**Catatan:** Total ATS digunakan untuk membantu interpretasi dan pengurutan kategori cluster, bukan sebagai atribut utama dalam proses K-Means.

## 4. Tahapan Pengolahan Data

Proses pengolahan data dilakukan melalui beberapa tahapan.

### 4.1 Pengumpulan Data

Mengunduh dataset jumlah Anak Tidak Sekolah tahun 2025 dari Banyuwangi Satu Data.

### 4.2 Data Understanding

Memahami struktur dataset dengan memeriksa:
- Jumlah baris dan kolom.
- Nama atribut.
- Tipe data.
- Nilai kosong.
- Statistik deskriptif.
- Data berdasarkan tahun dan bulan.

### 4.3 Seleksi Data

Memilih data tahun 2025 pada bulan Oktober karena periode tersebut menyediakan data untuk seluruh 25 kecamatan.

### 4.4 Data Cleaning

Melakukan pemeriksaan dan penanganan data, meliputi:
- Mengubah atribut numerik ke tipe data yang sesuai.
- Memeriksa nilai kosong.
- Menghapus data yang tidak lengkap.
- Memeriksa data kecamatan yang duplikat.

### 4.5 Feature Selection

Memilih tiga atribut utama yang digunakan dalam proses clustering:
- DO
- LTM
- BPB

### 4.6 Menghitung Total ATS

Total ATS dihitung menggunakan rumus:

Total ATS = DO + LTM + BPB

Data yang telah dipersiapkan disimpan dalam file:

`hasil_proses/data_ats_oktober_2025_siap_model.csv`

**Catatan:** Data diproses menggunakan nilai asli tanpa normalisasi, mengikuti pendekatan perhitungan yang digunakan pada Excel.

## 5. Proses Clustering Menggunakan K-Means

Proses clustering dilakukan menggunakan Python dan library Scikit-learn.

Tahapan proses K-Means:

1. Membaca data hasil preprocessing.
2. Menentukan atribut DO, LTM, dan BPB.
3. Menentukan jumlah cluster sebanyak tiga.
4. Menentukan centroid awal dari Pesanggaran, Rogojampi, dan Wongsorejo.
5. Menghitung jarak setiap kecamatan terhadap centroid menggunakan jarak Euclidean.
6. Menempatkan setiap kecamatan ke cluster dengan jarak terdekat.
7. Memperbarui posisi centroid berdasarkan rata-rata anggota cluster.
8. Mengulangi proses sampai kondisi konvergen atau iterasi berhenti.

### Rumus Jarak Euclidean

d(x,c) = √[(DOx - DOc)² + (LTMx - LTMc)² + (BPBx - BPBc)²]

Keterangan:
- x = data kecamatan.
- c = centroid cluster.
- d = jarak antara data dan centroid.

### Penentuan Kategori Prioritas

Setelah proses clustering selesai, cluster diurutkan berdasarkan rata-rata Total ATS dari yang terendah hingga tertinggi.

Pemetaan kategori:
- Cluster dengan rata-rata Total ATS terendah menjadi Prioritas Rendah.
- Cluster berikutnya menjadi Prioritas Sedang.
- Cluster dengan rata-rata Total ATS tertinggi menjadi Prioritas Tinggi.

## 6. Evaluasi Model K-Means

Evaluasi dilakukan menggunakan dua metrik, yaitu Silhouette Score dan SSE.

### 6.1 Silhouette Score

Silhouette Score digunakan untuk mengukur kualitas pengelompokan dengan melihat kedekatan data terhadap cluster sendiri dan pemisahannya dari cluster lain.

Interpretasi umum:
- Mendekati 1: pengelompokan semakin baik.
- Mendekati 0: antarcluster saling berdekatan.
- Bernilai negatif: terdapat kemungkinan data berada pada cluster yang kurang sesuai.

### 6.2 SSE (Sum of Squared Errors)

SSE digunakan untuk mengukur jumlah kuadrat jarak setiap data terhadap centroid pada cluster masing-masing.

Semakin kecil nilai SSE, semakin kompak anggota cluster terhadap centroidnya. Namun, SSE tidak dapat digunakan sebagai satu-satunya ukuran kualitas clustering karena nilainya cenderung menurun ketika jumlah cluster ditambah.

### 6.3 Hasil Evaluasi

Berdasarkan hasil evaluasi model K=3:

| Metode Evaluasi | Nilai |
|---|---:|
| Silhouette Score | 0,3534 |
| SSE | 65.845,8214 |

Hasil Silhouette Score menunjukkan bahwa struktur cluster sudah terbentuk, tetapi pemisahan antarcluster masih belum terlalu kuat.

**Catatan:** Evaluasi yang diterapkan pada program saat ini menggunakan Silhouette Score dan SSE untuk model K=3. Elbow Method belum diterapkan sehingga belum ada perbandingan eksperimental untuk membuktikan K=3 sebagai jumlah cluster paling optimal.

## 7. Hasil Pengelompokan

Berdasarkan hasil clustering, diperoleh tiga kelompok prioritas:

| Cluster | Kategori | Jumlah Kecamatan | Rata-rata Total ATS |
|---|---|---:|---:|
| 1 | Prioritas Rendah | 12 | 129,58 |
| 2 | Prioritas Sedang | 7 | 225,71 |
| 3 | Prioritas Tinggi | 6 | 391,00 |
| **Total** | | **25** | |

Interpretasi hasil:

- Prioritas Rendah: kelompok kecamatan dengan rata-rata Total ATS paling rendah.
- Prioritas Sedang: kelompok kecamatan dengan rata-rata Total ATS di tingkat menengah.
- Prioritas Tinggi: kelompok kecamatan dengan rata-rata Total ATS paling tinggi.

Hasil ini dapat digunakan sebagai informasi pendukung untuk melihat wilayah yang membutuhkan perhatian lebih besar.

## 8. Implementasi Aplikasi Web

Aplikasi web dikembangkan menggunakan:
- Python sebagai bahasa pemrograman.
- Flask sebagai framework aplikasi web.
- Pandas untuk membaca dan mengolah data.
- HTML untuk struktur halaman.
- CSS untuk tampilan halaman.
- Joblib untuk menyimpan dan membaca model K-Means.
- Openpyxl untuk membantu pembuatan file Excel.

### Fitur Aplikasi

1. Dashboard utama: menampilkan ringkasan hasil clustering.
2. Informasi cluster: menampilkan jumlah kecamatan pada setiap kategori.
3. Grafik: menampilkan perbandingan jumlah kecamatan dan rata-rata ATS.
4. Tabel hasil clustering: menampilkan data kecamatan beserta kategori prioritasnya.
5. Pencarian: mencari kecamatan berdasarkan nama wilayah.
6. Filter kategori: menyaring data berdasarkan tingkat prioritas.
7. Download Excel: mengunduh hasil clustering dan ringkasan cluster.

### Cara Kerja Aplikasi Web

Aplikasi membaca file `hasil_clustering_k3.csv` yang telah dihasilkan dari proses clustering sebelumnya.

Flask kemudian mengolah ringkasan data dan mengirimkannya ke halaman `index.html` untuk ditampilkan sebagai dashboard.

Aplikasi tidak menjalankan ulang proses K-Means ketika dashboard dibuka. Aplikasi hanya membaca hasil clustering yang telah disimpan.

## 9. Struktur Folder Proyek

```text
SistemATS/
│
├── dataset/
│   └── JUMLAH ANAK TIDAK SEKOLAH_2025.csv
│
├── hasil_proses/
│   ├── data_ats_oktober_2025_siap_model.csv
│   ├── hasil_clustering_k3.csv
│   ├── model_kmeans_k3.pkl
│   ├── pemetaan_cluster.pkl
│   ├── evaluasi_k3.csv
│   ├── ringkasan_cluster.csv
│   ├── visualisasi_clustering.png
│   └── jumlah_kecamatan_cluster.png
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── proses_data.py
├── model_kmeans.py
├── evaluasi.py
├── interpretasi.py
├── visualisasi.py
├── app.py
│
├── requirements.txt
└── venv/
```

## 10. Langkah Menjalankan Program

### 10.1 Membuka Folder Proyek

Buka folder proyek melalui Visual Studio Code.

### 10.2 Mengaktifkan Virtual Environment

Pada terminal Visual Studio Code, jalankan:

```bash
venv\Scripts\activate
```

### 10.3 Menginstal Library

Jalankan perintah:

```bash
pip install -r requirements.txt
```

Pastikan seluruh library yang dibutuhkan sudah terpasang.

### 10.4 Menjalankan Preprocessing

Jalankan:

```bash
python proses_data.py
```

Tahap ini digunakan untuk membersihkan, menyeleksi, dan menyiapkan data sebelum clustering.

### 10.5 Menjalankan K-Means

Jalankan:

```bash
python model_kmeans.py
```

Tahap ini menghasilkan pengelompokan 25 kecamatan menjadi tiga cluster.

### 10.6 Menjalankan Evaluasi

Jalankan:

```bash
python evaluasi.py
```

Tahap ini menghitung Silhouette Score dan SSE serta menyimpan hasil evaluasi.

### 10.7 Menjalankan Interpretasi

Jalankan:

```bash
python interpretasi.py
```

Tahap ini menghasilkan ringkasan karakteristik setiap cluster.

### 10.8 Menjalankan Visualisasi

Jalankan:

```bash
python visualisasi.py
```

Tahap ini menghasilkan visualisasi hasil clustering.

### 10.9 Menjalankan Aplikasi Web

Jalankan:

```bash
python app.py
```

Setelah server berjalan, buka alamat berikut pada browser:

```text
http://127.0.0.1:5000
```

Dashboard aplikasi akan ditampilkan melalui browser.

## 11. Keterangan File Program

| File | Fungsi |
|---|---|
| `proses_data.py` | Melakukan preprocessing data. |
| `model_kmeans.py` | Melakukan proses clustering menggunakan K-Means. |
| `evaluasi.py` | Menghitung Silhouette Score dan SSE. |
| `interpretasi.py` | Membuat ringkasan karakteristik cluster. |
| `visualisasi.py` | Membuat grafik hasil clustering. |
| `app.py` | Menjalankan aplikasi web Flask. |
| `index.html` | Menampilkan struktur halaman dashboard. |
| `style.css` | Mengatur tampilan dashboard. |

## 12. Kesimpulan

Sistem Pendukung Keputusan ini menerapkan metode K-Means untuk mengelompokkan 25 kecamatan di Kabupaten Banyuwangi berdasarkan karakteristik jumlah Anak Tidak Sekolah pada Oktober 2025.

Hasil clustering menghasilkan tiga kategori prioritas, yaitu rendah sebanyak 12 kecamatan, sedang sebanyak 7 kecamatan, dan tinggi sebanyak 6 kecamatan.

Hasil tersebut kemudian diimplementasikan ke dalam aplikasi web berbasis Flask agar informasi hasil pengelompokan dapat ditampilkan secara lebih terstruktur dan mudah dipahami.

Sistem ini berfungsi sebagai alat bantu penyedia informasi dalam menentukan wilayah yang perlu mendapatkan perhatian lebih. Hasil pengelompokan bukan merupakan keputusan kebijakan yang mutlak dan tetap perlu mempertimbangkan kondisi di lapangan.