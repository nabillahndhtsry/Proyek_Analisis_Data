# E-Commerce Data Analysis Dashboard 📊

Dashboard ini dibuat sebagai proyek akhir untuk analisis data menggunakan Python, mulai dari tahap pembersihan data hingga visualisasi interaktif menggunakan Streamlit.

## Setup Environment - Anaconda 
```bash
conda create --name main-ds python=3.9
conda activate main-ds
pip install -r requirements.txt

## Setup Environment - Shell/Terminal
mkdir proyek_analisis_data
cd proyek_analisis_data
pip install -r requirements.txt

## Run Streamlit App
streamlit run dashboard/dashboard.py

📝 Informasi Proyek
# Proyek Analisis Data: E-Commerce Public Dataset
- Nama: Nabillah Indah Tsuraya
- ID Dicoding: CDCC488D6X2661

🚀 Insight Tahapan Analisis
1. Gathering Data
Pada tahap ini, saya mengumpulkan berbagai dataset dari Olist E-Commerce yang mencakup tabel pelanggan, pesanan, item pesanan, produk, hingga ulasan pelanggan. Seluruh data ini kemudian digabungkan untuk mendapatkan dataset yang komprehensif.

2. Assessing Data
Saya melakukan pemeriksaan kualitas pada dataset yang telah digabungkan. Ditemukan beberapa masalah seperti:

Kesalahan tipe data pada kolom waktu (masih berupa object).

Adanya missing values pada kolom ulasan dan nama kategori produk.

Data diverifikasi bebas dari duplikasi yang signifikan.

3. Cleaning Data
Untuk memastikan analisis yang akurat, saya melakukan langkah-langkah berikut:

Mengubah tipe data kolom tanggal menjadi format datetime.

Melakukan imputasi pada missing values di kategori produk dengan label "Unknown" agar data pesanan tetap terhitung dalam analisis pendapatan.

Mengisi komentar review yang kosong dengan label "No comment".

4. Exploratory Data Analysis (EDA)
Eksplorasi dilakukan untuk menjawab pertanyaan bisnis:

Revenue 2017: Ditemukan kategori produk yang paling banyak menghasilkan pendapatan.

Customer Satisfaction: Ditemukan bahwa ketepatan waktu pengiriman sangat mempengaruhi skor review pada periode sibuk (Q4 2017).

5. Explanatory Analysis (Visualization)
Saya membuat visualisasi yang menerapkan prinsip integritas dan estetika:

Bar Chart: Menunjukkan 10 kategori produk teratas dengan pendapatan tertinggi menggunakan palet warna kontras.

RFM Analysis: Mengidentifikasi pelanggan terbaik berdasarkan Recency, Frequency, dan Monetary untuk memberikan rekomendasi strategi retensi pelanggan yang lebih tajam.