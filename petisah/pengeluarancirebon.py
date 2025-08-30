import os
import pandas as pd
from datetime import datetime

kolom = [
    "TAKANA",
    "MAKAN",
    "KASBON CIREBON",
    "TRANSPORTASI",
    "RUMAH",
    "PERLENGKAPAN TOKO",
    "KOSMETIK",
    "KOSAN",
    "KASBON KOSAN",
    "LAIN LAIN",
    "TAGIHAN",
    "G MINGGU/HARRIAN"
]

BASE_DIR = "laporan/Cirebon"
os.makedirs(BASE_DIR, exist_ok=True)

def get_file_name(bulan=None, tahun=None):
    if bulan is None:
        bulan = datetime.now().strftime("%B")
    if tahun is None:
        tahun = datetime.now().strftime("%Y")
    return os.path.join(BASE_DIR, f"Pengeluaran_{bulan}_{tahun}.csv")

def load_or_create_file():
    nama_file = get_file_name()
    if os.path.exists(nama_file):
        df = pd.read_csv(nama_file)
    else:
        df = pd.DataFrame(columns=kolom)
        df.to_csv(nama_file, index=False)
        print(f"File baru dibuat: {nama_file}")
    return df, nama_file

def input_perkolom():
    """Input data satu per kolom"""
    data = {}
    for k in kolom:
        isi = input(f"Masukkan {k} (Enter jika kosong): ").strip()
        data[k] = isi if isi else ""
    return data

def input_satu_baris_fleksibel():
    """Input nama kolom dan nilai fleksibel, bisa huruf besar/kecil"""
    print("\nMasukkan data sebagai pasangan kolom=nilai, pisahkan koma.")
    print("Contoh: makan=100000, takana=50000, kosan=200000")
    baris = input("Input: ").strip()

    data = {k: "" for k in kolom}  # default kosong
    for pasangan in baris.split(","):
        if "=" in pasangan:
            key, val = pasangan.split("=", 1)
            key_clean = key.strip().upper()  # normalisasi huruf besar
            # cocokkan dengan kolom (huruf besar)
            kolom_cocok = next((c for c in kolom if c.upper() == key_clean), None)
            if kolom_cocok:
                data[kolom_cocok] = val.strip()
    return data

def tutup_laporan(df, nama_file):
    df_copy = df.copy()
    for k in kolom:
        df_copy[k] = pd.to_numeric(df_copy[k], errors="coerce").fillna(0)

    total = df_copy.sum()
    total_row = {k: total.get(k, 0) for k in kolom}

    # hapus Total lama kalau ada
    df = df[~df.apply(lambda r: str(r[kolom[0]])=="Total:", axis=1)]

    # tambahkan total baru
    df = pd.concat([df, pd.DataFrame([total_row])], ignore_index=True)
    df.iloc[-1, 0] = "Total:"

    df.to_csv(nama_file, index=False)
    print(f"\nLaporan pengeluaran ditutup. Total ditambahkan ke {nama_file}")
    return df

def main():
    df, nama_file = load_or_create_file()
    print(f"\nFile aktif: {nama_file}")

    while True:
        print("\n=== MENU PENGELUARAN CIREBON ===")
        print("1. Input per kolom")
        print("2. Input satu baris fleksibel")
        print("3. Tutup laporan")
        print("4. Keluar")
        pilih = input("Pilih menu (1/2/3/4): ").strip()

        if pilih == "1":
            data_baru = input_perkolom()
            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)
            df.to_csv(nama_file, index=False)
            print("Data berhasil disimpan.")

        elif pilih == "2":
            data_baru = input_satu_baris_fleksibel()
            df = pd.concat([df, pd.DataFrame([data_baru])], ignore_index=True)
            df.to_csv(nama_file, index=False)
            print("Data berhasil disimpan.")

        elif pilih == "3":
            df = tutup_laporan(df, nama_file)

        elif pilih == "4":
            break
        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()
