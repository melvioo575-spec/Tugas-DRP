import pandas as pd
from pathlib import Path

# Menentukan lokasi folder project
folder = Path(__file__).resolve().parent.parent

# Membaca hasil tahap sebelumnya
data = pd.read_csv(
    folder / "hasil_perbaikan" / "01_tanpa_duplikat.csv"
)

# Menghapus spasi berlebih menggunakan str.strip()
for kolom in data.select_dtypes(include="object").columns:
    data[kolom] = data[kolom].str.strip()

# Menyamakan format huruf menggunakan str.title()
for kolom in data.select_dtypes(include="object").columns:
    data[kolom] = data[kolom].str.title()

# Menyimpan hasil standarisasi ke CSV baru
data.to_csv(
    folder / "hasil_perbaikan" / "02_standarisasi_teks.csv",
    index=False
)

print("Standarisasi data berhasil!")
print("Hasil berhasil disimpan!")