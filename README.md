# 🛠️ GeoText Pro: Map Scrapper & WA Formatter

**GeoText Pro** adalah aplikasi web multifungsi berbasis Streamlit yang dirancang untuk efisiensi kerja. Aplikasi ini menggabungkan pencarian data lokasi tanpa _keyword_ dengan alat pemformatan pesan WhatsApp otomatis dari data Excel/CSV.

## 🔗 Live Demo

Coba aplikasinya di sini: **[https://mapscrapper.streamlit.app](https://mapscrapper.streamlit.app)**

---

## ✨ Fitur Utama

### 1. 📍 Map Scrapper (POI)

Menarik data tempat (Points of Interest) di sekitar koordinat menggunakan data **OpenStreetMap (OSM)**.

- **Auto-Coordinate Extraction**: Ekstraksi Latitude & Longitude otomatis dari URL Google Maps.
- **Keyword-Free**: Mengambil semua data yang tersedia (toko, kantor, fasilitas umum) tanpa filter manual.
- **Highway & Waterway Filter**: Algoritma pembersihan otomatis yang membuang data jalan, gang, dan sungai agar hasil CSV fokus pada tempat bisnis.
- **Visualisasi Peta**: Peta interaktif untuk melihat sebaran titik secara langsung.

### 2. 📝 WhatsApp Text Extractor

Mengubah file data mentah (Excel/CSV) menjadi format pesan WhatsApp yang rapi dan terstruktur.

- **Grouping by Outlet**: Mengelompokkan data pelanggan berdasarkan nama outlet secara otomatis.
- **Product Name Cleaning**: Membersihkan kode produk (misal: "1001:MULIA" menjadi "Mulia").
- **Multi-File Support**: Mendukung format `.csv` dan `.xlsx`.
- **Ready-to-Copy**: Hasil teks ditampilkan dalam area teks yang mudah disalin.

---

## 🎨 UI/UX & Theme

Aplikasi ini menggunakan **High-Contrast Theme** untuk memastikan aksesibilitas maksimal:

- **Locked Light Mode**: Memaksa aplikasi tetap dalam mode terang untuk menghindari teks yang tidak terbaca akibat pengaturan sistem pengguna.
- **Modern Sidebar**: Menggunakan `streamlit-option-menu` untuk navigasi antar fitur yang lebih halus.
- **Clean Layout**: Card-based design dengan bayangan halus untuk tampilan yang lebih profesional.

---

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/) & [Streamlit Option Menu](https://github.com/victoryhb/streamlit-option-menu)
- **Data Processing**: [Pandas](https://pandas.pydata.org/), [Openpyxl](https://openpyxl.readthedocs.io/)
- **API**: [OpenStreetMap Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API)
- **Regex**: Coordinate extraction logic.

---

## 🚀 Instalasi Lokal

1. **Clone Repo:**

```bash
git clone https://github.com/wrdsnf/mapscrapper.git
cd mapscrapper

```

2. **Install Requirements:**

```bash
pip install -r requirements.txt

```

3. **Running:**

```bash
streamlit run app.py

```

---

## 🛡️ Requirements

Pastikan file `requirements.txt` lo berisi:

```text
streamlit
pandas
requests
streamlit-option-menu
openpyxl

```

---

_Dibuat untuk mempermudah pekerjaan harian dengan otomatisasi data._

---
