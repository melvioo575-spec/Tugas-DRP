import pandas as pd
from pathlib import Path

# Lokasi folder utama
folder = Path(__file__).resolve().parent.parent

# Membaca data mentah
data = pd.read_csv(folder / "data_mentah" / "vgsales.csv")

# Menghapus data duplikat
data_bersih = data.drop_duplicates()

# Menampilkan hasil
print("Data sebelum:", len(data))
print("Data sesudah:", len(data_bersih))
print("Duplikat dihapus:", len(data) - len(data_bersih))

# Menyimpan hasil ke CSV
data_bersih.to_csv(
    folder / "hasil_perbaikan" / "01_tanpa_duplikat.csv",
    index=False
)

print("Data berhasil disimpan!")