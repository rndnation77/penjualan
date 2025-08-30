import os

def main():
    while True:
        print("\n=== MENU CIREBON ===")
        print("1. Penjualan Cirebon")
        print("2. Pengeluaran Cirebon")
        print("3. Kembali ke menu utama")

        pilihan = input("Pilih menu (1/2/3): ").strip()

        if pilihan == "1":
            os.system("python penjualan_cirebon.py")
        elif pilihan == "2":
            os.system("python pengeluarancirebon.py")
        elif pilihan == "3":
            print("Kembali ke menu utama...")
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
