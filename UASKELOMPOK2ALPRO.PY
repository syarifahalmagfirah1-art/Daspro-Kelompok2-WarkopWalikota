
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

# Fungsi Ini dibuat oleh syarifah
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

# Fungsi Ini dibuat oleh fakhrul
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


# Fungsi Ini dibuat oleh fahim
def fahim_cek_voucher(fahim_kode_voucher, fahim_nama_pelanggan, fahim_nim_ketua):
    fahim_valid = False
    fahim_nama = fahim_nama_pelanggan.replace(" ", "").upper()
    fahim_voucher = fahim_kode_voucher.strip().upper()

    if len(fahim_nama) >= 3 and len(fahim_voucher) == 8:
        fahim_awalan = fahim_nama[-3:]
        fahim_dua_angka = fahim_voucher[-2:]

        fahim_angka = True
        for fahim_huruf in fahim_dua_angka:
            if fahim_huruf not in "0123456789":
                fahim_angka = False

        if fahim_voucher[:3] == fahim_awalan and fahim_angka:
            fahim_angka_pertama = int(fahim_dua_angka[0])
            fahim_angka_kedua = int(fahim_dua_angka[1])
            fahim_selisih = abs(fahim_angka_pertama - fahim_angka_kedua)
            fahim_digit_nim = int(fahim_nim_ketua[-1])

            if fahim_selisih == fahim_digit_nim:
                fahim_valid = True

    return fahim_valid


# Fungsi Ini dibuat oleh nayla
def nayla_laporan_harian(
    nayla_nama_pelanggan, nayla_kode_pesanan, nayla_jumlah_pesanan, nayla_subtotal, nayla_diskon_khusus, nayla_diskon_voucher, 
    nayla_pajak,nayla_total_bayar,nayla_mode, nayla_tanggal):
    if nayla_mode == "SIMPAN":
        print("\n========== STRUK WARKOP WALIKOTA ==========")
        print("Tanggal:", nayla_tanggal)
        print("Nama pelanggan:", nayla_nama_pelanggan)
        print("-------------------------------------------")

        for nayla_i in range(len(nayla_kode_pesanan)):
            nayla_posisi = nayla_kode_pesanan[nayla_i] - 1
            nayla_jumlah = nayla_jumlah_pesanan[nayla_i]
            nayla_harga = harga_menu[nayla_posisi] * nayla_jumlah

            print(nama_menu[nayla_posisi])
            print(nayla_jumlah, " x Rp", harga_menu[nayla_posisi], " = Rp", nayla_harga)

        print("-------------------------------------------")
        print("Subtotal             : Rp", nayla_subtotal)
        print("Diskon Kelompok 2    : Rp", nayla_diskon_khusus)
        print("Diskon Voucher       : Rp", nayla_diskon_voucher)
        print("Pajak PB1            : Rp", nayla_pajak)
        print("TOTAL BAYAR          : Rp", nayla_total_bayar)
        print("===========================================")

        nayla_file = open("laporan_warkop_walikota.txt", "a")
        nayla_file.write("Nama pelanggan: " + nayla_nama_pelanggan + "\n")
        nayla_file.write("Tanggal: " + nayla_tanggal + "\n")

        for nayla_i in range(len(nayla_kode_pesanan)):
            nayla_posisi = nayla_kode_pesanan[nayla_i] - 1
            nayla_file.write(nama_menu[nayla_posisi] + " | " + str(nayla_jumlah_pesanan[nayla_i]) + " x Rp" + str(harga_menu[nayla_posisi]) + "\n")

        nayla_file.write("Subtotal: " + str(nayla_subtotal) + "\n")
        nayla_file.write("Diskon kelompok: " + str(nayla_diskon_khusus) + "\n")
        nayla_file.write("Diskon voucher: " + str(nayla_diskon_voucher) + "\n")
        nayla_file.write("Pajak PB1: " + str(nayla_pajak) + "\n")
        nayla_file.write("TOTAL BAYAR: " + str(nayla_total_bayar) + "\n")
        nayla_file.write("REKAP;" + nayla_tanggal + ";" + str(nayla_total_bayar) + "\n")
        nayla_file.write("-------------------------------------------\n")
        nayla_file.close()

    elif nayla_mode == "TUTUP":
        print("\n========== LAPORAN PENDAPATAN HARIAN ==========")
        nayla_total_pendapatan = 0

        # Mode "a" membuat file jika belum ada, sehingga tidak crash
        nayla_file = open("laporan_warkop_walikota.txt", "a")
        nayla_file.close()

        nayla_file = open("laporan_warkop_walikota.txt", "r")
        for nayla_baris in nayla_file:
            nayla_data = nayla_baris.strip().split(";")

            # Hanya transaksi pada tanggal shift ini yang dijumlahkan
            if nayla_data[0] == "REKAP" and nayla_data[1] == nayla_tanggal:
                nayla_total_pendapatan = ( nayla_total_pendapatan + int(nayla_data[2]))

        nayla_file.close()
        print("Total Pendapatan Harian: Rp", nayla_total_pendapatan)
        print("===============================================")



# PROGRAM UTAMA 
def syarifah_program_utama():
    print("======================================")
    print("       KASIR WARKOP WALIKOTA")
    print("             KELOMPOK 2")
    print("======================================")

    syarifah_tanggal = input("Tanggal shift (DD-MM-YYYY): ").strip()
    while ( len(syarifah_tanggal) != 10 or syarifah_tanggal[2] != "-" or syarifah_tanggal[5] != "-" or ";" in syarifah_tanggal):
        syarifah_tanggal = input("Format salah. Tanggal (DD-MM-YYYY): ").strip()

    syarifah_lanjut = True

    while syarifah_lanjut == True:
        syarifah_nama_pelanggan = input( "\nMasukkan nama pelanggan: ").strip()

        while len(syarifah_nama_pelanggan) == 0:
            print("Nama pelanggan tidak boleh kosong.")
            syarifah_nama_pelanggan = input("Masukkan nama pelanggan: ").strip()

        syarifah_hasil_pesanan = syarifah_proses_pesanan()
        syarifah_kode_pesanan = syarifah_hasil_pesanan[0]
        syarifah_jumlah_pesanan = syarifah_hasil_pesanan[1]
        syarifah_subtotal = syarifah_hasil_pesanan[2]
        syarifah_total_porsi = syarifah_hasil_pesanan[3]
        syarifah_jumlah_pisang_epe = syarifah_hasil_pesanan[4]

        if len(syarifah_kode_pesanan) > 0:
            syarifah_diskon_voucher = 0
            syarifah_pakai_voucher = input("Apakah menggunakan voucher? (Y/T): ").upper()

            if syarifah_pakai_voucher == "Y":
                syarifah_kode_voucher = input("Masukkan kode voucher: ").upper()

                if fahim_cek_voucher( syarifah_kode_voucher, syarifah_nama_pelanggan, nim_ketua): 
                    syarifah_diskon_voucher = 5000
                    print("Voucher valid. Potongan Rp5.000 diberikan.")
                else:
                    print("Voucher tidak valid. Tidak ada potongan voucher.")
            else:
                print("Voucher tidak digunakan.")

            syarifah_hasil_hitung = fakhrul_hitung_diskon_biaya(
                syarifah_subtotal,
                syarifah_total_porsi,
                syarifah_jumlah_pisang_epe,
                syarifah_diskon_voucher
            )
            syarifah_diskon_khusus = syarifah_hasil_hitung[0]
            syarifah_pajak = syarifah_hasil_hitung[1]
            syarifah_total_bayar = syarifah_hasil_hitung[2]

            nayla_laporan_harian(
                syarifah_nama_pelanggan,
                syarifah_kode_pesanan,
                syarifah_jumlah_pesanan,
                syarifah_subtotal,
                syarifah_diskon_khusus,
                syarifah_diskon_voucher,
                syarifah_pajak,
                syarifah_total_bayar,
                "SIMPAN",
                syarifah_tanggal
            )

        print("\n1. Pelanggan berikutnya")
        print("2. TUTUP KASIR")
        syarifah_pilihan = input("Pilih (1/2): ").strip()

        while syarifah_pilihan not in ["1", "2"]:
            syarifah_pilihan = input("Masukkan 1 atau 2: ").strip()

        if syarifah_pilihan == "2":
            syarifah_lanjut = False

    nayla_laporan_harian("", [], [], 0, 0, 0, 0, 0, "TUTUP", syarifah_tanggal)
    print("Kasir telah ditutup. Terima kasih.")


syarifah_program_utama()
