# Praktikum Kecerdasan Buatan - Pertemuan 3

Nama: Amalia Maharani Andessy  
NIM: H1D024032

Repository ini berisi tugas praktikum Kecerdasan Buatan pada pertemuan 3 yang membahas penerapan metode Fuzzy Mamdani untuk menyelesaikan dua studi kasus.

---

## Studi Kasus 1
Program digunakan untuk menentukan jumlah stok optimal pada toko hewan berdasarkan beberapa variabel seperti jumlah barang terjual, permintaan, harga, dan profit. Metode Fuzzy Mamdani digunakan untuk membantu pengambilan keputusan dalam kondisi yang tidak pasti.

---

## Studi Kasus 2
Program digunakan untuk menentukan tingkat kepuasan pelayanan masyarakat berdasarkan beberapa variabel, yaitu:
- Kejelasan Informasi
- Kejelasan Persyaratan
- Kemampuan Petugas
- Ketersediaan Sarana dan Prasarana

Output dari program ini adalah nilai tingkat kepuasan pelayanan dalam rentang 0–400 beserta kategorinya.

---

## Penjelasan Program

Program ini menggunakan metode Fuzzy Mamdani yang terdiri dari beberapa tahapan utama:

### 1. Inisialisasi Variabel
Program mendefinisikan variabel input dengan rentang nilai 0–100, serta variabel output dengan rentang 0–400.

### 2. Pembentukan Himpunan Fuzzy
Setiap variabel input dibagi menjadi tiga kategori:
- Tidak Memuaskan
- Cukup Memuaskan
- Memuaskan

Sedangkan variabel output dibagi menjadi lima kategori:
- Tidak Memuaskan
- Kurang Memuaskan
- Cukup Memuaskan
- Memuaskan
- Sangat Memuaskan

Fungsi keanggotaan yang digunakan adalah bentuk segitiga (triangular).

### 3. Fuzzifikasi
Nilai input diubah menjadi derajat keanggotaan (μ) dengan nilai antara 0 sampai 1. Tahap ini bertujuan untuk menentukan seberapa besar suatu nilai termasuk dalam kategori tertentu.

### 4. Inferensi (Aturan Fuzzy)
Program menggunakan 13 aturan (rule) sesuai dengan soal. Setiap aturan menggunakan operator:
- AND → minimum (min)
- OR → maksimum (max)

Setiap rule menghasilkan nilai firing strength (α).

### 5. Agregasi
Hasil dari semua aturan digabungkan berdasarkan kategori output dengan mengambil nilai maksimum.

### 6. Defuzzifikasi
Tahap akhir adalah mengubah hasil fuzzy menjadi nilai tegas menggunakan metode centroid (titik pusat area).

### 7. Penentuan Kategori
Nilai akhir dikategorikan menjadi:
- Tidak Memuaskan
- Kurang Memuaskan
- Cukup Memuaskan
- Memuaskan
- Sangat Memuaskan

---

## Tools
- Python
- scikit-fuzzy
- matplotlib

---

## Cara Menjalankan

1. Buka terminal
2. Masuk ke folder project
3. Jalankan perintah berikut:

python "studi kasus 1.py"  
python "studi kasus 2.py"

---

## Kesimpulan
Metode Fuzzy Mamdani dapat digunakan untuk membantu pengambilan keputusan berdasarkan data yang tidak pasti dengan menghasilkan output berupa nilai dan kategori yang mudah dipahami.