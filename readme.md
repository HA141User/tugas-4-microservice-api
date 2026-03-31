# Tugas Microservice API

Laporan dan implementasi pengembangan microservice berbasis REST API untuk pengelolaan data pengguna dan item. Aplikasi ini dibangun menggunakan framework **FastAPI** untuk pengelolaan routing dan validasi data, **SQLAlchemy** sebagai ORM (Object-Relational Mapping), dan **SQLite** sebagai sistem manajemen basis data.

**Informasi Mahasiswa:**

- **Nama:** Muhammad Hairi
- **NIM:** H071241055
- **Mata Kuliah:** Pemrograman Web Lanjutan

---

## 🚀 Fitur Utama

Tujuan utama dari proyek ini adalah mengimplementasikan dan membuktikan fungsionalitas dari fitur-fitur inti berikut:

1. **Operasional CRUD**: Create, Read, Update, dan Delete pada entitas data barang/produk.
2. **Autentikasi Pengguna**: Alur pendaftaran (Register) dan masuk (Login) menggunakan simulasi token akses.
3. **Role-Based Access Control (RBAC)**: Kontrol akses berbasis peran yang membedakan hak otorisasi antara `user` biasa dan `admin`.
4. **Automated Testing**: Pengujian terotomatisasi menggunakan Pytest dengan memanfaatkan database SQLite In-Memory (`sqlite:///:memory:`) agar tidak mengontaminasi database utama.

---

## 📂 Struktur Direktori

Proyek ini diorganisasikan ke dalam modul-modul yang terpisah agar kode lebih rapi dan mudah diuji:

```text
tugas-4-microservice-api/
│
├── app/                  # Folder utama Microservice
│   ├── __init__.py
│   ├── database.py       # Konfigurasi koneksi SQLite & SQLAlchemy
│   ├── main.py           # Entry point FastAPI, endpoint API, & skema Pydantic
│   └── models.py         # Definisi model tabel database (User & Item)
│
├── .gitignore            # File dan folder yang diabaikan oleh Git
├── README.md             # Dokumentasi proyek
├── app.db                # File database SQLite utama (terbuat otomatis)
│
# --- File Pengujian (Testing) ---
├── conftest.py           # Konfigurasi environment & database testing
├── test_auth.py          # Pengujian skenario Register dan Login
├── test_crud.py          # Pengujian operasi CRUD Items dengan token
└── test_rbac.py          # Pengujian akses endpoint khusus Admin
```

---

## 🛠️ Persiapan dan Instalasi

Pastikan Python sudah terinstal di sistem Anda. Ikuti langkah-langkah berikut untuk menjalankan proyek ini secara lokal:

### Clone Repositori

```bash
git clone https://github.com/USERNAME_KAMU/tugas-4-microservice-api.git
cd tugas-4-microservice-api
```

### Buat Virtual Environment (Opsional namun disarankan)

```bash
python -m venv venv

# Aktivasi di Windows:
venv\Scripts\activate

# Aktivasi di Mac/Linux:
source venv/bin/activate
```

### Instal Dependensi

```bash
pip install "fastapi[all]" sqlalchemy pytest httpx
```

---

## 🏃‍♂️ Cara Menjalankan Aplikasi

Untuk menjalankan server pengembangan FastAPI, gunakan perintah berikut di terminal:

```bash
uvicorn app.main:app --reload
```

Aplikasi akan berjalan di `http://127.0.0.1:8000`. Anda bisa mengakses dokumentasi interaktif (Swagger UI) yang disediakan otomatis oleh FastAPI di `http://127.0.0.1:8000/docs`.

---

## 🧪 Cara Menjalankan Pengujian (Testing)

Pengujian dilakukan menggunakan pustaka Pytest dan TestClient dari FastAPI. Skenario pengujian mencakup autentikasi, CRUD item, dan validasi RBAC.

Pastikan Anda berada di root direktori proyek, lalu jalankan perintah:

```bash
python -m pytest -v
```

Jika semua implementasi sudah benar, terminal akan menampilkan hasil `passed` untuk seluruh test case yang dijalankan.
