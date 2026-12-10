# 🏎️ AutoPredict — Prediksi Harga Mobil Bekas

Aplikasi web interaktif untuk mengestimasi harga jual mobil bekas di pasar otomotif Indonesia berdasarkan spesifikasi kendaraan menggunakan algoritma **Random Forest Regressor**.

Aplikasi dikembangkan menggunakan **Python** dan **Streamlit**, serta menyediakan antarmuka multi-halaman bertema *racing* yang modern dan dapat diakses melalui browser.

---

## 📋 Daftar Isi

- [✨ Fitur](#-fitur)
- [🚀 Demo](#-demo)
- [🛠️ Teknologi](#️-teknologi)
- [📁 Struktur Project](#-struktur-project)
- [💻 Instalasi Lokal](#-instalasi-lokal)
- [▶️ Menjalankan Aplikasi](#️-menjalankan-aplikasi)
- [📖 Cara Penggunaan](#-cara-penggunaan)
- [🤖 Detail Model Machine Learning](#-detail-model-machine-learning)
- [🔧 Troubleshooting](#-troubleshooting)
- [📊 Sumber Dataset](#-sumber-dataset)
- [⚠️ Disclaimer](#️-disclaimer)

---

## ✨ Fitur

- **Estimasi Harga Instan (IDR)** — Menghasilkan estimasi harga mobil bekas langsung dalam Rupiah beserta rentang wajar (± MAE) berdasarkan spesifikasi kendaraan.
- **Konfigurator Lengkap (17 Fitur)** — Input meliputi merek, lokasi penjual, tipe plat nomor, tahun produksi, transmisi, jarak tempuh (km), serta 11 fitur ekstra kendaraan.
- **Multi-Halaman** — Dilengkapi dengan halaman **Beranda**, **Prediksi Harga**, **Informasi Model**, **Informasi Dataset**, dan **Profil Pembuat**.
- **Evaluasi & Visualisasi Model** — Menampilkan perbandingan performa algoritma (Random Forest, Linear Regression, Gradient Boosting, KNN) dengan grafik interaktif Plotly.
- **Eksplorasi Dataset** — Menampilkan ringkasan, grafik rata-rata harga per merek, filter data langsung dari `data/used_car.csv`, dan kamus data.
- **Antarmuka Modern** — Desain UI bertema *dark racing* dengan efek *glassmorphism* dan animasi halus.

---

## 🚀 Demo

> Ganti URL berikut setelah aplikasi berhasil dipublikasikan.

**Live Demo:**

`https://<username>-prediksi-harga-mobil-app.streamlit.app`

---

## 🛠️ Teknologi

| Komponen | Versi | Keterangan |
|---|---|---|
| Python | 3.10–3.12 | Bahasa pemrograman utama |
| Streamlit | 1.40.0 | Framework untuk membangun aplikasi web interaktif |
| scikit-learn | 1.6.1 | Pipeline preprocessing & Random Forest Regressor |
| joblib | 1.4.2 | Serialisasi dan pemuatan model |
| pandas | 2.2.3 | Manipulasi dan pengolahan data |
| NumPy | 2.2.6 | Komputasi numerik |
| Plotly | 5.24.1 | Visualisasi grafik interaktif |

> ⚠️ **Catatan Kompatibilitas**
>
> Versi `scikit-learn` harus disesuaikan dengan versi yang digunakan ketika model dilatih (`1.6.1`) agar file `model_harga_mobil.joblib` dapat dimuat tanpa error.

---

## 📁 Struktur Project

```text
prediksi-harga-mobil/
│
├── app.py                        # Entry point, navigasi sidebar, dan Beranda
├── ui_shared.py                  # CSS kustom global & styling komponen UI
│
├── data/
│   └── used_car.csv              # Dataset mobil bekas Indonesia (609 data)
│
├── halaman/                      # Folder modul halaman
│   ├── __init__.py
│   ├── prediksi.py               # Form konfigurator & hasil estimasi harga
│   ├── model_data.py             # Ringkasan model & perbandingan performa algoritma
│   ├── tentang.py                # Dokumentasi & eksplorasi dataset
│   └── pembuat.py                # Profil anggota kelompok & teknologi
│
├── model_harga_mobil.joblib      # Model ML terlatih (Pipeline + Random Forest)
├── requirements.txt              # Daftar dependencies Python
└── README.md                     # Dokumentasi project
```

---

## 💻 Instalasi Lokal

### Prasyarat

- Python versi **3.10–3.12** (disarankan Python 3.12)
- `pip` (Python Package Installer)
- Git

### Langkah Instalasi

1. **Clone Repository**
   ```bash
   git clone [https://github.com/](https://github.com/)<username>/prediksi-harga-mobil.git
   cd prediksi-harga-mobil
   ```

2. **Buat dan Aktifkan Virtual Environment**
   ```bash
   python -m venv venv
   ```
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   **Linux/macOS:**
   ```bash
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

---

## ▶️ Menjalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi dapat diakses melalui browser di `http://localhost:8501`.

### Opsi Tambahan

- **Port khusus:** `streamlit run app.py --server.port 8502`
- **Akses jaringan lokal:** `streamlit run app.py --server.address 0.0.0.0`

---

## 📖 Cara Penggunaan

1. Buka menu di sidebar sebelah kiri untuk berpindah antarhalaman (**Beranda**, **Prediksi Harga**, **Informasi Model**, **Informasi Dataset**, **Profil Pembuat**).
2. Masuk ke halaman **Prediksi Harga**, lalu isi spesifikasi kendaraan:
   - **Identitas:** Merek mobil, lokasi penjual, tipe plat nomor (`even plate` / `odd plate`).
   - **Spesifikasi:** Tahun produksi (`1990–2026`), transmisi (`Manual` / `Automatic`), jarak tempuh (`km`).
   - **Fitur Ekstra:** Centang fitur yang tersedia (Rear Camera, Sun Roof, Keyless Push Start, 360 Camera View, dll.).
3. Klik **⚡ HITUNG ESTIMASI HARGA ⚡**.
4. Lihat hasil estimasi harga dalam Rupiah beserta rentang wajar (± MAE) dan rincian telemetri data yang diproses.

---

## 🤖 Detail Model Machine Learning

- **Algoritma:** **Random Forest Regressor** (Ensemble Learning)
- **Pembagian Data:** 80% Training (487 data) | 20% Testing (122 data)
- **Metrik Evaluasi:**
  - **R² Score:** `0.5200`
  - **MAE:** `Rp 31.257.090`
  - **RMSE:** `Rp 49.546.726`
- **17 Fitur Input:**
  - **Kategorikal:** `brand`, `location`, `transmission`, `plate type`
  - **Numerik:** `year`, `mileage (km)`
  - **Binary (0/1):** `rear camera`, `sun roof`, `auto retract mirror`, `electric parking brake`, `map navigator`, `vehicle stability control`, `keyless push start`, `sports mode`, `360 camera view`, `power sliding door`, `auto cruise control`

---

## 🔧 Troubleshooting

| Error / Permasalahan | Kemungkinan Penyebab | Solusi |
|---|---|---|
| `AttributeError: _RemainderColsList` | Ketidakcocokan versi `scikit-learn`. | Gunakan `scikit-learn==1.6.1` sesuai `requirements.txt`. |
| `ModuleNotFoundError: No module named 'joblib'` | Dependencies belum terinstal atau venv belum aktif. | Aktifkan virtual environment lalu jalankan `pip install -r requirements.txt`. |
| `FileNotFoundError: model_harga_mobil.joblib` | Aplikasi dijalankan di luar folder utama project. | Pastikan terminal berada di direktori root `prediksi-harga-mobil`. |
| Halaman kosong / duplikasi menu | Folder bernama `pages/` bentrok dengan multipage native Streamlit. | Pastikan modul halaman tetap berada di folder `halaman/`. |

---

## 📊 Sumber Dataset

| Informasi | Detail |
|---|---|
| **Nama Dataset** | Used Car Listings in Indonesia |
| **Kontributor** | indraputra21 |
| **Platform** | Kaggle |
| **Jumlah Data** | 609 data bersih (0 missing values & duplikat) |

**Link Dataset:** [Used Car Listings in Indonesia – Kaggle](https://www.kaggle.com/datasets/indraputra21/used-car-listings-in-indonesia)

---

## ⚠️ Disclaimer

Aplikasi ini dikembangkan untuk tujuan edukasi dan demonstrasi penerapan Machine Learning. Estimasi harga didasarkan pada pola data historis dan bukan harga jual resmi ataupun pengganti penilaian profesional.

---

<p align="center">
  Dibuat dengan ❤️ menggunakan <b>Streamlit + scikit-learn</b>
</p>