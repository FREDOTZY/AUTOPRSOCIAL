# PR.SOCIAL Instagram Automation (`AUTOPRSOCIAL`)

Script otomatisasi tugas **Instagram** (Follow, Like, dan Comment) untuk platform **PR.SOCIAL** berbasis Python dengan dashboard terminal real-time, proteksi lisensi **Device ID** terhubung ke **Firebase Firestore + Cloudflare Worker**, serta dukungan **Auto-DoH (`1.1.1.1`)** agar lancar di Termux maupun PC tanpa perlu setting DNS manual.

## Fitur Utama

* **Eksekusi GraphQL Instagram:** Mendukung tugas `Follow`, `Like`, dan `Comment` secara otomatis dengan ekstraksi token & `doc_id` dinamis.

* **Dashboard Terminal Live:** Menampilkan status pengerjaan bertahap (`Start → Eksekusi → Jeda → Verifikasi`), saldo aktif, saldo pending, durasi runtime, dan riwayat sesi.

* **Auto-Retry & Anti-Idle:** Penanganan otomatis saat rate-limit (`429`), pergantian akun utama (`409`), penyegaran sesi, serta dukungan `termux-wake-lock` agar tetap berjalan saat layar HP mati.

* **Proteksi Lisensi Device ID (Server-Side):** Sistem aktivasi berbasis Device ID unik dengan verifikasi bertanda tangan HMAC-SHA256 dan konfirmasi langsung ke WhatsApp Admin.

* **Auto-DoH (`1.1.1.1` / `dns.google`):** Otomatis melewati blokir DNS operator (seperti XL Axiata) langsung dari dalam aplikasi tanpa perlu install WARP atau ganti Private DNS.

* **Compiled C-Extension (`.so` / `.pyd`):** Kode inti dapat dikompilasi menjadi ekstensi native (`botprsocial.cpython-*.so` / `.pyd`) untuk menjaga keamanan kode dan performa di Termux, Linux, maupun Windows.

## Paket Lisensi & Order

| Durasi | Harga | 
| ----- | ----- | 
| **7 Days** | Rp 15.000 (`15K`) | 
| **30 Days** | Rp 25.000 (`25K`) | 

1. Jalankan script dengan perintah `python run.py`.

2. Pilih menu **`2` (Beli / Request Lisensi ke Admin)**, pilih durasi paket, dan masukkan username kamu.

3. Sistem akan otomatis mengarahkan ke WhatsApp Admin beserta **ID Request** dan **Device ID** untuk aktivasi.

4. Setelah mendapatkan **License Key** (`PRS-XXXX-XXXX-XXXX-XXXX`), pilih menu **`1` (Aktivasi / Login dengan License Key)**.

## Instalasi & Build (Termux)

Pastikan Python dan compiler C (`clang`) sudah terpasang di Termux:

```
pkg update && pkg upgrade -y
pkg install python clang git -y

```

Clone repository ini lalu instal dependensi dan compile ekstensi Cython-nya (jika tersedia `botprsocial.cpp`):

```
git clone https://github.com/FREDOTZY/AUTOPRSOCIAL.git
cd AUTOPRSOCIAL
pip install -r requirements.txt setuptools
python setup.py build_ext --inplace

```

## Instalasi (PC Windows)

1. Install **Python 3.10+** dari python.org (wajib centang **Add Python to PATH**).

2. Clone atau ekstrak repository ini, buka **PowerShell** di dalam foldernya, lalu jalankan:

```
git clone https://github.com/FREDOTZY/AUTOPRSOCIAL.git
cd AUTOPRSOCIAL
pip install -r requirements.txt
python run.py

```

## Cara Menjalankan

Jalankan launcher utama:

```
python run.py

```

### Daftar Perintah di Menu Utama

| Perintah | Keterangan | 
| ----- | ----- | 
| `start` | Memulai worker otomatisasi tugas Instagram | 
| `info` | Menampilkan status akun PR.SOCIAL, Instagram, saldo, dan pengaturan | 
| `relog` | Memperbarui cookie login PR.SOCIAL | 
| `reig` | Memperbarui cookie login Instagram | 
| `check` | Melihat riwayat tugas (`history.log`) dan log debug (`debug_ig.log`) | 
| `reset` | Menghapus cache `social_account_id` | 
| `clear` | Membersihkan tampilan layar terminal | 
| `exit` | Keluar dari program | 

## Persiapan Cookie

* **Cookie PR.SOCIAL:** Login ke `https://pr.social/dashboard` melalui browser, lalu salin header `Cookie` dari DevTools / Network Inspector.

* **Cookie Instagram:** Gunakan **Kiwi Browser** atau **Chrome** dengan ekstensi **CookieDough**, login ke akun Instagram yang terdaftar di PR.SOCIAL, lalu salin seluruh cookie-nya.

## Author

* **Peus de Paull** — **GitHub:** https://github.com/FREDOTZY