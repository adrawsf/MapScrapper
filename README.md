# 📍 MapScrapper: Geo-Radius POI Scraper

**MapScrapper** adalah aplikasi web interaktif berbasis Python yang memungkinkan pengguna untuk menarik semua data tempat (Points of Interest) dalam radius tertentu dari titik koordinat tertentu tanpa perlu memasukkan _keyword_ pencarian. Aplikasi ini menggunakan data dari **OpenStreetMap (OSM)** via Overpass API, sehingga 100% gratis dan tidak memerlukan API Key atau kartu kredit.

## 🔗 Live Demo

Coba aplikasinya langsung di sini: **[https://mapscrapper.streamlit.app](https://mapscrapper.streamlit.app)**

## ✨ Fitur Utama

- **Auto-Coordinate Extraction**: Cukup paste link Google Maps, dan aplikasi akan otomatis mengambil titik Latitude & Longitude-nya.
- **Keyword-Free Search**: Menarik semua data yang tersedia di area tersebut (Restoran, ATM, Sekolah, Kantor, dll.) tanpa harus memfilter kategori secara manual.
- **Advanced Data Cleaning**: Algoritma untuk membuang data "sampah" seperti nama jalan, gang, sungai, hingga tiang listrik agar hasil CSV benar-benar bersih berisi tempat bisnis/POI saja.
- **Visualisasi Peta Interaktif**: Lihat sebaran titik yang ditemukan langsung di peta aplikasi sebelum men-download-nya.
- **Export to CSV**: Download hasil pencarian yang sudah bersih dalam format CSV siap pakai.

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/) (Dashboard UI)
- **Data Source**: [OpenStreetMap](https://www.openstreetmap.org/) via Overpass API
- **Processing**: [Pandas](https://pandas.pydata.org/) (Data Manipulation) & [Requests](https://requests.readthedocs.io/) (API Calls)
- **Regex**: Untuk ekstraksi koordinat dari URL Google Maps.

## 🚀 Cara Menjalankan Secara Lokal

1. **Clone repositori ini:**

```bash
git clone https://github.com/wrdsnf/mapscrapper.git
cd mapscrapper

```

2. **Install dependencies:**

```bash
pip install -r requirements.txt

```

3. **Jalankan aplikasi:**

```bash
streamlit run app.py

```

## 📖 Cara Penggunaan

1. Buka [Google Maps](https://google.com/maps) dan cari lokasi pusat yang diinginkan.
2. Copy link panjang dari address bar browser.
3. Paste link tersebut ke kolom input di aplikasi MapScrapper.
4. Atur **Radius** (dalam meter) menggunakan slider di sidebar.
5. Klik **🚀 Mulai Scraping** dan tunggu proses selesai.
6. Lihat hasilnya di tabel, cek sebarannya di peta, dan klik **Download CSV**.

## 🛡️ Kenapa Pake OSM?

Berbeda dengan Google Places API yang memerlukan kartu kredit untuk verifikasi billing dan membatasi jumlah _request_ gratis, aplikasi ini menggunakan **Overpass API (OSM)** yang _open-source_ dan bebas digunakan oleh siapa pun tanpa biaya.
