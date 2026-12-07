<p align="center">
  <img src="./assets/readme-cover.svg" alt="SmartPOS oleh Muhammad Fiqri Firmansyah (312310629), Endang Sirait (312310588), dan Muhammad Adrian Arsy Fadila (312310648), Universitas Pelita Bangsa" width="100%">
</p>

## Tujuan Proyek

SmartPOS merupakan aplikasi POS untuk mensimulasikan alur kerja toko secara terintegrasi. Pengguna dapat mengelola kategori dan produk, memantau persediaan, memproses penjualan, serta meninjau laporan dan riwayat transaksi. Proyek ini dibuat untuk menerapkan konsep CRUD, query SQL berparameter, relasi tabel, dan transaksi database menggunakan Flask serta SQLite.

<p align="center">
  <strong>Kelola Produk</strong> &nbsp;→&nbsp;
  <strong>Pantau Stok</strong> &nbsp;→&nbsp;
  <strong>Proses Penjualan</strong> &nbsp;→&nbsp;
  <strong>Tinjau Laporan</strong>
</p>

<p align="center">
  <a href="#alur-aplikasi">Alur Aplikasi</a> ·
  <a href="#fitur-utama">Jelajahi Fitur</a> ·
  <a href="#tampilan-aplikasi">Tampilan Aplikasi</a> ·
  <a href="#cara-menjalankan">Panduan Instalasi</a> ·
  <a href="#database-dan-migrasi">Struktur Database</a>
</p>

## Fitur Utama

- 📊 **Dashboard** — ringkasan produk, stok, transaksi dan pendapatan hari ini, serta peringatan stok menipis.
- 🏷️ **Kategori & produk** — tambah, edit, cari, dan urutkan produk berdasarkan kategori.
- 🔢 **Kode otomatis** — kode mengikuti kategori, misalnya `AKS001` untuk Aksesoris dan `DRK001` untuk Minuman.
- 🛒 **Kasir** — cari produk berdasarkan nama/kode, kelola keranjang, checkout, dan hitung kembalian.
- 📦 **Kontrol stok** — atur batas minimum, catat stok masuk/keluar, dan lihat riwayat. Penjualan otomatis mengurangi stok.
- 🧾 **Riwayat transaksi** — lihat detail dan ekspor laporan Excel berdasarkan filter tanggal.
- 💾 **Backup database** — buat dan unduh salinan database.
- 🎨 **UI responsif** — tampilan berbahasa Indonesia dengan palet hijau-krem.

## Alur Aplikasi

```mermaid
flowchart LR
    A["Kelola kategori dan produk"] --> B["Atur stok dan batas minimum"]
    B --> C["Cari produk di Kasir"]
    C --> D["Checkout dan hitung kembalian"]
    D --> E["Stok berkurang otomatis"]
    E --> F["Riwayat transaksi dan laporan"]
    F --> G["Ekspor Excel atau buat backup"]
```

Produk dengan riwayat perubahan stok atau transaksi tidak dapat dihapus. Kategori yang masih digunakan produk juga tidak dapat dihapus.

## Tampilan Aplikasi

Screenshot berikut menggunakan data demo, bukan database toko sebenarnya.

<table>
  <tr>
    <td width="50%" valign="top">
      <strong>Dashboard</strong><br>
      <img src="./assets/readme-screenshots/dashboard.png" alt="Dashboard dengan ringkasan stok, penjualan, dan peringatan stok menipis" width="100%">
      <p>Ringkasan kondisi toko, pendapatan hari ini, dan produk yang perlu diisi ulang.</p>
    </td>
    <td width="50%" valign="top">
      <strong>Produk</strong><br>
      <img src="./assets/readme-screenshots/produk.png" alt="Daftar produk dengan filter kategori, harga, dan stok" width="100%">
      <p>Kelola produk, lihat kategori dan harga, serta pantau stok dan batas minimumnya.</p>
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <strong>Kasir</strong><br>
      <img src="./assets/readme-screenshots/kasir.png" alt="Halaman kasir dengan daftar produk dan panel keranjang" width="100%">
      <p>Cari produk dan susun keranjang sebelum menyimpan transaksi.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong>Riwayat Stok</strong><br>
      <img src="./assets/readme-screenshots/riwayat-stok.png" alt="Riwayat stok masuk, stok keluar, dan penjualan" width="100%">
      <p>Lacak perubahan stok, termasuk pengurangan otomatis setelah checkout.</p>
    </td>
    <td width="50%" valign="top">
      <strong>Riwayat Transaksi</strong><br>
      <img src="./assets/readme-screenshots/riwayat-transaksi.png" alt="Daftar transaksi dengan filter tanggal dan tombol ekspor Excel" width="100%">
      <p>Tinjau pembayaran dan kembalian, filter tanggal, lalu ekspor laporan ke Excel.</p>
    </td>
  </tr>
</table>

## Cara menjalankan

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python init_db.py
python app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python init_db.py
python app.py
```

Buka [http://127.0.0.1:5000](http://127.0.0.1:5000) di browser. `init_db.py` menyiapkan tabel dan data awal; aman dijalankan kembali karena produk awal tidak diduplikasi.

## Penggunaan singkat

1. Tambahkan kategori dan produk melalui menu **Kategori** dan **Produk**.
2. Atur stok atau batas minimum produk dari halaman produk.
3. Tambahkan barang masuk/keluar lewat tombol **Atur Stok**. Catatan perubahan dapat dilihat di **Riwayat Stok**.
4. Cari produk di **Kasir**, masukkan ke keranjang, lalu selesaikan checkout.
5. Lihat transaksi, detail, dan ekspor Excel dari **Riwayat Transaksi**.
6. Buat salinan database melalui **Backup Database**.

### Kode produk

Prefix bawaan: Aksesoris `AKS`, Alat Tulis `ALT`, Elektronik `ELE`, Kebutuhan Harian `KEB`, Makanan `MAK`, dan Minuman `DRK`. Untuk kategori lain, prefix dibuat dari tiga karakter alfanumerik pertama nama kategori. Kode produk ditentukan di server dan nomor berikutnya dibuat otomatis.

## Database dan migrasi

Database SQLite berada di `database/smartpos.db`. Sebelum memperbarui database proyek yang sudah berisi data, buat backup terlebih dahulu, lalu jalankan:

```bash
python init_db.py
```

Inisialisasi menyelaraskan kode produk lama, menambahkan batas minimum stok, dan membuat catatan saldo awal berdasarkan stok yang tersedia saat itu. Riwayat perubahan stok sebelum fitur ini diaktifkan tidak dapat direkonstruksi. Inisialisasi tidak menghapus produk atau transaksi yang sudah ada.

Tabel utama: `kategori`, `produk`, `transaksi`, `detail_transaksi`, dan `riwayat_stok`. Detail transaksi dan riwayat stok menyimpan snapshot nama/kode agar catatan tetap terbaca setelah informasi produk diedit.

```mermaid
erDiagram
    KATEGORI ||--o{ PRODUK : mengelompokkan
    PRODUK ||--o{ DETAIL_TRANSAKSI : tercatat
    TRANSAKSI ||--o{ DETAIL_TRANSAKSI : memuat
    PRODUK ||--o{ RIWAYAT_STOK : mencatat
```

## Teknologi dan struktur proyek

- Python, Flask, SQLite (`sqlite3`), dan Jinja2
- Bootstrap 5, Bootstrap Icons, dan JavaScript
- OpenPyXL untuk ekspor Excel

```text
app.py              Route Flask dan query database
database.py         Koneksi dan lokasi database
schema.sql          Struktur tabel serta indeks
init_db.py          Inisialisasi, migrasi, dan data awal
product_codes.py    Pembuatan serta migrasi kode produk
templates/          Halaman aplikasi
static/css/         Gaya antarmuka
static/js/          Interaksi halaman
database/           Database lokal
backups/            File backup lokal
exports/            Hasil ekspor lokal
```

## Catatan

- Proyek ini ditujukan untuk penggunaan lokal/pembelajaran, bukan deployment produksi. Belum tersedia login dan hak akses pengguna.
- Pemulihan (restore) backup dan pemindaian barcode dengan kamera/scanner belum tersedia.
- Database, backup, hasil ekspor, environment virtual, dan file `.env` dikecualikan dari Git agar data lokal tidak ikut terunggah.
- Untuk mengganti secret key development, atur environment variable `SMARTPOS_SECRET_KEY`.
