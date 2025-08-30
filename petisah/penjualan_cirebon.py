import pandas as pd
import os
from datetime import datetime

# Folder khusus untuk laporan Penjualan Cirebon
BASE_DIR = os.path.join("laporan", "Cirebon")
os.makedirs(BASE_DIR, exist_ok=True)

# Nama kolom untuk Penjualan Cirebon
kolom_cirebon = [
    "TANGGAL",
    "PENJUALAN ACC",
    "PENJUALAN XP",
    "TFM ADMIN",
    "TF KOKO",
    "GESEK BCA",
    "GESEK MANDIRI",
    "QRIS BCA"
]

def get_file_name(bulan=None, tahun=None):
    if bulan is None:
        bulan = datetime.now().strftime("%B")   # contoh: April
    if tahun is None:
        tahun = datetime.now().strftime("%Y")   # contoh: 2025
    return os.path.join(BASE_DIR, f"Penjualan_{bulan}_{tahun}.csv")

def load_or_create_file():
    nama_file = get_file_name()
    if os.path.exists(nama_file):
        df = pd.read_csv(nama_file)
    else:
        df = pd.DataFrame(columns=kolom_cirebon)
        df.to_csv(nama_file, index=False)
        print(f"File baru dibuat: {nama_file}")
    return df, nama_file

def input_data():
    data = {}
    for k in kolom_cirebon:
        if k == "TANGGAL":
            tgl_input = input("Masukkan tanggal (ddmmyyyy), Enter untuk hari ini: ").strip()
            if tgl_input:
                try:
                    tgl = datetime.strptime(tgl_input, "%d%m%Y")
                    data[k] = tgl.strftime("%d-%m-%Y")  # format dd-mm-yyyy
                except ValueError:
                    print("Format salah, gunakan ddmmyyyy (contoh 05042025)")
                    data[k] = datetime.now().strftime("%d-%m-%Y")
            else:
                data[k] = datetime.now().strftime("%d-%m-%Y")
        else:
            isi = input(f"Masukkan {k} (Enter jika kosong): ").strip()
            data[k] = isi if isi else ""
    return data

def tutup_laporan(df, nama_file):
    df_copy = df.copy()
    for k in kolom_cirebon:
        if k != "TANGGAL":
            df_copy[k] = pd.to_numeric(df_copy[k], errors="coerce").fillna(0)

    total = df_copy.drop(columns=["TANGGAL"]).sum()

    total_row = {k: total.get(k, 0) for k in kolom_cirebon}
    total_row["TANGGAL"] = "Total:"

    df = df[df["TANGGAL"] != "Total:"]  # hapus total lama
    df = pd.concat([df, pd.DataFrame([total_row])], ignore_index=True)

    df.to_csv(nama_file, index=False)
    print(f"\nLaporan Penjualan Cirebon ditutup. Total ditambahkan ke {nama_file}")
    return df

def main():
    df, nama_file = load_or_create_file()
    print(f"\nFile aktif (Penjualan Cirebon): {nama_file}")

    while True:
        print("\n=== MENU PENJUALAN CIREBON ===")
        print("1. Input data baru")
        print("2. Tutup laporan")
        print("3. Keluar")
        pilih = input("Pilih menu (1/2/3): ").strip()

        if pilih == "1":
            data_baru = input_data()

            # Cek tanggal sama → replace
            if data_baru["TANGGAL"] in df["TANGGAL"].values:
                df = df[df["TANGGAL"] != data_baru["TANGGAL"]]
                print(f"Data tanggal {data_baru['TANGGAL']} diperbarui.")

            df = df[df["TANGGAL"] != "Total:"]  # hapus total lama

            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)
            df.to_csv(nama_file, index=False)
            print(f"Data berhasil disimpan ke {nama_file}")

        elif pilih == "2":
            df = tutup_laporan(df, nama_file)

        elif pilih == "3":
            print("Keluar dari menu Penjualan Cirebon.")
            break

        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
