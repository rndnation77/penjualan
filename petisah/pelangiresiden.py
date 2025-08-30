import pandas as pd
import os
from datetime import datetime

# Folder laporan Rumah Pelangi
BASE_DIR = os.path.join("laporan", "PelangiResiden")
os.makedirs(BASE_DIR, exist_ok=True)

kolom_bulanan = ["KAMAR", "TANGGAL JATUH TEMPO", "HARGA KAMAR", "DEPOSIT"]
kolom_harian = ["KAMAR", "TANGGAL", "HARGA"]

def get_file_name(mode, bulan=None, tahun=None):
    if bulan is None:
        bulan = datetime.now().strftime("%B")
    if tahun is None:
        tahun = datetime.now().strftime("%Y")
    return os.path.join(BASE_DIR, f"{mode}_{bulan}_{tahun}.csv")

def load_or_create_file(mode):
    nama_file = get_file_name(mode)
    kolom = kolom_bulanan if mode == "Bulanan" else kolom_harian
    if os.path.exists(nama_file):
        df = pd.read_csv(nama_file)
    else:
        df = pd.DataFrame(columns=kolom)
        df.to_csv(nama_file, index=False)
        print(f"File baru dibuat: {nama_file}")
    return df, nama_file, kolom

def input_bulanan():
    data = {}
    data["KAMAR"] = input("Masukkan nomor/nama kamar: ").strip()

    tgl_input = input("Masukkan tanggal jatuh tempo (ddmmyyyy), Enter untuk hari ini: ").strip()
    if tgl_input:
        try:
            tgl = datetime.strptime(tgl_input, "%d%m%Y")
            data["TANGGAL JATUH TEMPO"] = tgl.strftime("%d-%m-%Y")
        except ValueError:
            print("Format salah, gunakan ddmmyyyy (contoh 05042025)")
            data["TANGGAL JATUH TEMPO"] = datetime.now().strftime("%d-%m-%Y")
    else:
        data["TANGGAL JATUH TEMPO"] = datetime.now().strftime("%d-%m-%Y")

    data["HARGA KAMAR"] = input("Masukkan harga kamar: ").strip()
    data["DEPOSIT"] = input("Masukkan deposit: ").strip()
    return data

def input_harian_manual():
    kamar = input("Masukkan nomor/nama kamar: ").strip()
    tanggal = input("Masukkan tanggal inap (contoh 01-06): ").strip()
    harga = input("Masukkan harga (contoh 16000): ").strip()
    print(f"kamar: {kamar}\ttanggal: {tanggal}\tharga: Rp{int(harga):,}.00")
    return [{"KAMAR": kamar, "TANGGAL": tanggal, "HARGA": harga}]

def main():
    while True:
        print("\n=== MENU RUMAH PELANGI ===")
        print("1. Input Bulanan")
        print("2. Input Harian/Mingguan")
        print("3. Keluar")
        pilih = input("Pilih menu (1/2/3): ").strip()

        if pilih == "1":
            mode = "Bulanan"
            df, nama_file, kolom = load_or_create_file(mode)
            data_baru = input_bulanan()
            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)

            # Urutkan berdasarkan kamar
            df = df.sort_values(by="KAMAR").reset_index(drop=True)
            df.to_csv(nama_file, index=False)
            print(f"Data berhasil disimpan dan diurutkan ke {nama_file}")

        elif pilih == "2":
            mode = "Harian"
            df, nama_file, kolom = load_or_create_file(mode)
            data_baru = input_harian_manual()
            df = pd.concat([df, pd.DataFrame(data_baru)], ignore_index=True)
            df.to_csv(nama_file, index=False)
            print(f"Data berhasil disimpan ke {nama_file}")

        elif pilih == "3":
            print("Keluar dari menu Rumah Pelangi.")
            break
        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
