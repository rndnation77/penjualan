import pandas as pd
import os
from datetime import datetime

# Nama kolom yang dibutuhkan
kolom = [
    "tanggal",
    "Penjualan toko",
    "Titanium",
    "Block B",
    "Block C",
    "Uang lebih",
    "tranfer",
    "Gaji",
    "Pengeluaran"
]

# Folder laporan khusus untuk cabang Petisan
BASE_DIR = os.path.join("laporan", "Petisan")
os.makedirs(BASE_DIR, exist_ok=True)   # bikin folder kalau belum ada

def get_file_name(bulan=None, tahun=None):
    if bulan is None:
        bulan = datetime.now().strftime("%B")   # contoh: Agustus
    if tahun is None:
        tahun = datetime.now().strftime("%Y")   # contoh: 2025
    return os.path.join(BASE_DIR, f"Penjualan_{bulan}_{tahun}.csv")

def load_or_create_file():
    nama_file = get_file_name()
    if os.path.exists(nama_file):
        df = pd.read_csv(nama_file)
    else:
        df = pd.DataFrame(columns=kolom)
        df.to_csv(nama_file, index=False)
        print(f"File baru dibuat: {nama_file}")
    return df, nama_file

def input_data():
    data = {}
    for k in kolom:
        if k == "tanggal":
            tgl_input = input("Masukkan tanggal (ddmmyyyy), Enter untuk hari ini: ").strip()
            if tgl_input:
                try:
                    tgl = datetime.strptime(tgl_input, "%d%m%Y")
                    data[k] = tgl.strftime("%d-%m-%Y")  # format dd-mm-yyyy
                except ValueError:
                    print("Format tanggal salah, gunakan ddmmyyyy (contoh 05042025)")
                    data[k] = datetime.now().strftime("%d-%m-%Y")
            else:
                data[k] = datetime.now().strftime("%d-%m-%Y")
        else:
            isi = input(f"Masukkan {k} (Enter jika kosong): ").strip()
            data[k] = isi if isi else ""
    return data

def tutup_laporan(df, nama_file):
    # Pastikan angka jadi numeric
    df_copy = df.copy()
    for k in kolom:
        if k != "tanggal":
            df_copy[k] = pd.to_numeric(df_copy[k], errors="coerce").fillna(0)

    # Hitung total
    total = df_copy.drop(columns=["tanggal"]).sum()

    # Buat row total
    total_row = {k: total.get(k, 0) for k in kolom}
    total_row["tanggal"] = "Total:"

    # Hapus dulu baris "Total:" lama jika ada
    df = df[df["tanggal"] != "Total:"]

    # Tambahkan row total di akhir
    df = pd.concat([df, pd.DataFrame([total_row])], ignore_index=True)

    # Simpan file
    df.to_csv(nama_file, index=False)
    print(f"\nLaporan ditutup. Total ditambahkan ke {nama_file}")
    return df

def main():
    df, nama_file = load_or_create_file()
    print(f"\nFile aktif: {nama_file}")

    while True:
        print("\n=== MENU PETISAN ===")
        print("1. Input data baru")
        print("2. Tutup laporan")
        print("3. Keluar")
        pilih = input("Pilih menu (1/2/3): ").strip()

        if pilih == "1":
            data_baru = input_data()

            # Cek apakah ada tanggal yang sama (replace)
            if data_baru["tanggal"] in df["tanggal"].values:
                df = df[df["tanggal"] != data_baru["tanggal"]]  # hapus data lama
                print(f"Data tanggal {data_baru['tanggal']} akan diperbarui.")

            # Hapus dulu baris Total: sebelum tambah data
            df = df[df["tanggal"] != "Total:"]

            # Tambahkan data baru
            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)

            # Simpan
            df.to_csv(nama_file, index=False)
            print(f"Data berhasil disimpan ke {nama_file}")

        elif pilih == "2":
            df = tutup_laporan(df, nama_file)

        elif pilih == "3":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()
