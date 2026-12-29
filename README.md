# Daspro-Kelompok2-WarkopWalikota
KELOMPOK 2:
Sistem Kasir Warkop Walikota  
Tugas Akhir UAS 

## Anggota Kelompok 2
| Nama | NIM | Peran |
|------|-----|-------|
| Syarifah Almagfirah (Ketua) | 266250100 | Fungsi Proses Pesanan & Program Utama |
| Muh. Fakhrul Rizky | 266250098 | Fungsi Diskon & Pajak |
| Fahim Maulidi Rahman | 266250097 | Fungsi Validasi Voucher |
| Nayla Alfadia | 266250099 | Fungsi Struk & File I/O Laporan |

## Pembagian Tugas
- **Syarifah - `syarifah_proses_pesanan` & `syarifah_program_utama`**: menampilkan menu, menerima input kode menu dan jumlah porsi secara berulang, memvalidasi stok, mengurangi stok setelah pesanan dikonfirmasi, menghitung subtotal dan total porsi, serta mengatur alur utama kasir.
- **Fakhrul - `fakhrul_hitung_diskon_biaya`**: menghitung diskon kelompok, potongan voucher, pajak PB1, dan total bayar.
- **Fahim - `fahim_cek_voucher`**: memvalidasi kode voucher sesuai aturan Kelompok 2 dan mengembalikan True/False.
- **Nayla - `nayla_laporan_harian`**: mode `SIMPAN` mencetak struk dan menambahkan transaksi ke `laporan_warkop_walikota.txt`; mode `TUTUP` membaca ulang file tersebut dan menampilkan Total Pendapatan Harian.

## Daftar Menu
| Kode | Menu | Kategori | Harga | Stok Awal |
|------|------|----------|-------|-----------|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp10.000 | 12 |

## Aturan Bisnis Kelompok 2
- **Diskon kelompok**: potongan Rp8.000 jika total pesanan minimal 4 porsi.
- **Voucher** (potongan Rp5.000):
  - panjang kode 8 karakter;
  - 3 karakter pertama sama dengan 3 huruf terakhir nama pelanggan (spasi diabaikan);
  - 2 karakter terakhir berupa angka yang selisihnya sama dengan digit terakhir NIM ketua (0), sehingga kedua angka harus sama;
  - 3 karakter di tengah bebas.
  - Contoh untuk pelanggan bernama `Andi`: `NDIABC11`.
- **Pajak PB1**: 5% dari subtotal setelah semua diskon. Pajak gratis jika memesan minimal 2 porsi Pisang Epe.

## Cara Menjalankan

python3 UASKELOMPOK2ALPRO.PY
1. Masukkan tanggal shift dengan format `DD-MM-YYYY`.
2. Masukkan nama pelanggan.
3. Masukkan kode menu (1-4), lalu jumlah porsi. Ulangi untuk menu lain.
4. Ketik `0` jika selesai memilih, lalu konfirmasi dengan `Y` (lanjut) atau `T` (batal).
5. Pilih `Y` jika menggunakan voucher dan masukkan kodenya, atau `T` jika tidak.
6. Struk tampil di terminal dan tersimpan ke `laporan_warkop_walikota.txt`.
7. Pilih `1` untuk pelanggan berikutnya, atau `2` (TUTUP KASIR) untuk mengakhiri shift dan menampilkan Total Pendapatan Harian.

**Catatan:** stok kembali ke jumlah awal setiap kali program dijalankan ulang. Total Pendapatan Harian menjumlahkan semua transaksi di file laporan yang tanggalnya sama dengan tanggal shift.

## Batasan Teknis
Tidak ada `import`, tidak ada dictionary/set/list comprehension/lambda/try-except/class. Hanya variabel, tipe data primitif, list paralel, string slicing/method dasar, if-elif-else, while/for, fungsi (`def`), dan `open()`.
