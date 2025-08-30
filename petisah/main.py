import os

# Pastikan semua modul cabang sudah ada di folder yang sama
import petisan
import cirebon
import pengeluarancirebon
import rumahpelangi
import pelangiresiden

def main():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Laporan Petisah")
        print("2. Laporan Cirebon (Penjualan)")
        print("3. Laporan Cirebon (Pengeluaran)")
        print("4. Laporan Rumah Pelangi")
        print("5. Laporan Pelangi Residen")
        print("6. Keluar")

        pilih = input("Pilih menu (1-6): ").strip()

        if pilih == "1":
            petisan.main()
        elif pilih == "2":
            cirebon.main()
        elif pilih == "3":
            pengeluarancirebon.main()
        elif pilih == "4":
            rumahpelangi.main()
        elif pilih == "5":
            pelangiresiden.main()
        elif pilih == "6":
            print("Keluar dari program utama.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1-6.")

if __name__ == "__main__":
    main()
