
Anggota kelompok 2:
 1. SYARIFAH ALMAGFIRAH_266250100 
 2. MUH. FAKHRUL RIZKY_266250098 
 3. FAHIM MAULIDI RAHMAN_266250097   
 4. NAYLA ALFADIA_266250099 

kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju","Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin","Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]
nim_ketua = "266250100"

# Fungsi ini dibuat oleh Syarifah 
def syarifah_proses_pesanan():
    syarifah_kode_pesanan = []
    syarifah_jumlah_pesanan = []
    syarifah_selesai = False

    while syarifah_selesai == False:
        print("\n========== DAFTAR MENU ==========")
        for syarifah_i in range(len(kode_menu)):
            print(kode_menu[syarifah_i], ". ",nama_menu[syarifah_i], " | Harga: Rp", harga_menu[syarifah_i]," | Stok: ", stok_menu[syarifah_i])

        print("Ketik 0 jika selesai memilih menu.")
        syarifah_input_kode = input("Masukkan kode menu: ")

        if syarifah_input_kode not in ["0", "1", "2", "3", "4"]:
            print("Kode menu tidak tersedia.")
        elif int(syarifah_input_kode) == 0:
            if len(syarifah_kode_pesanan) == 0:
                print("Tidak ada menu yang dipesan.")
                syarifah_selesai = True
            else:
                syarifah_konfirmasi = input("Konfirmasi pesanan? (Y/T): ").upper()

                if syarifah_konfirmasi == "Y":
                    syarifah_selesai = True
                    for syarifah_i in range(len(syarifah_kode_pesanan)):
                        syarifah_posisi = syarifah_kode_pesanan[syarifah_i] - 1
                        stok_menu[syarifah_posisi] = (stok_menu[syarifah_posisi]- syarifah_jumlah_pesanan[syarifah_i])
                    print("Pesanan berhasil dikonfirmasi.")
                elif syarifah_konfirmasi == "T":
                    syarifah_kode_pesanan = []
                    syarifah_jumlah_pesanan = []
                    print("Pesanan dibatalkan.")
                    syarifah_selesai = True
                else:
                    print("Masukkan Y atau T.")

        else:
            syarifah_kode = int(syarifah_input_kode)
            syarifah_posisi = syarifah_kode - 1
            syarifah_jumlah_sudah = 0

            for syarifah_i in range(len(syarifah_kode_pesanan)):
                if syarifah_kode_pesanan[syarifah_i] == syarifah_kode:
                    syarifah_jumlah_sudah = (syarifah_jumlah_pesanan[syarifah_i])

            syarifah_stok_tersedia = (stok_menu[syarifah_posisi] - syarifah_jumlah_sudah)

            if syarifah_stok_tersedia <= 0:
                print("Stok menu tersebut habis.")
            else:
                syarifah_jumlah = 0
                while syarifah_jumlah <= 0 or syarifah_jumlah > syarifah_stok_tersedia:
                    syarifah_input_jumlah = input("Masukkan jumlah porsi: ")
                    syarifah_angka = 0 < len(syarifah_input_jumlah) <= 3
                    for syarifah_huruf in syarifah_input_jumlah:
                        if syarifah_huruf not in "0123456789":
                            syarifah_angka = False

                    syarifah_jumlah = 0
                    if syarifah_angka:
                        syarifah_jumlah = int(syarifah_input_jumlah)

                    if syarifah_jumlah <= 0 or syarifah_jumlah > syarifah_stok_tersedia:
                        print("Jumlah tidak valid. Stok tersedia:", syarifah_stok_tersedia)

                syarifah_ditemukan = False

                for syarifah_i in range(len(syarifah_kode_pesanan)):
                    if syarifah_kode_pesanan[syarifah_i] == syarifah_kode:
                        syarifah_jumlah_pesanan[syarifah_i] = (
                            syarifah_jumlah_pesanan[syarifah_i]
                            + syarifah_jumlah
                        )
                        syarifah_ditemukan = True

                if syarifah_ditemukan == False:
                    syarifah_kode_pesanan.append(syarifah_kode)
                    syarifah_jumlah_pesanan.append(syarifah_jumlah)

                print("Menu berhasil ditambahkan.")

    syarifah_subtotal = 0
    syarifah_total_porsi = 0
    syarifah_jumlah_pisang_epe = 0

    for syarifah_i in range(len(syarifah_kode_pesanan)):
        syarifah_posisi = syarifah_kode_pesanan[syarifah_i] - 1
        syarifah_subtotal = syarifah_subtotal + (
            harga_menu[syarifah_posisi]
            * syarifah_jumlah_pesanan[syarifah_i])
        syarifah_total_porsi = (syarifah_total_porsi + syarifah_jumlah_pesanan[syarifah_i])

        if syarifah_kode_pesanan[syarifah_i] == 3:
            syarifah_jumlah_pisang_epe = syarifah_jumlah_pesanan[syarifah_i]

    return [syarifah_kode_pesanan, syarifah_jumlah_pesanan, syarifah_subtotal,syarifah_total_porsi, syarifah_jumlah_pisang_epe]

    def fakhrul_hitung_diskon_biaya(
    fakhrul_subtotal, fakhrul_total_porsi,
    fakhrul_jumlah_pisang_epe, fakhrul_diskon_voucher):
    fakhrul_diskon_khusus = 0

    if fakhrul_total_porsi >= 4:
        fakhrul_diskon_khusus = 8000

    fakhrul_subtotal_setelah_diskon = (fakhrul_subtotal - fakhrul_diskon_khusus - fakhrul_diskon_voucher)

    if fakhrul_subtotal_setelah_diskon < 0:
        fakhrul_subtotal_setelah_diskon = 0

    if fakhrul_jumlah_pisang_epe >= 2:
        fakhrul_pajak = 0
    else:
        fakhrul_pajak = fakhrul_subtotal_setelah_diskon * 5 // 100

    fakhrul_total_bayar = (fakhrul_subtotal_setelah_diskon + fakhrul_pajak)

    return [fakhrul_diskon_khusus, fakhrul_pajak, fakhrul_total_bayar]
