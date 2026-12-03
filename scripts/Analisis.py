import pandas as pd
import os

# 1. Persiapan Data
data = pd.read_csv("hasil_perbaikan/02_standarisasi_teks.csv")

# Folder hasil analisis
os.makedirs("hasil_analisis", exist_ok=True)

# 2. Pemetaan Kolom
print("Waktu: Year")
print("Angka: NA_Sales, EU_Sales, JP_Sales, Other_Sales, Global_Sales")
print("Kategori: Platform, Genre, Publisher")
print("Identitas: Name")

# 3. Kolom Turunan
data["Tahun"] = pd.to_numeric(data["Year"], errors="coerce")

# 4. Perhitungan KPI
kpi = pd.DataFrame({
    "Keterangan": ["Jumlah Game", "Total Penjualan",
                   "Rata-rata Penjualan", "Penjualan Tertinggi"],
    "Nilai": [
        data["Name"].nunique(),
        data["Global_Sales"].sum(),
        data["Global_Sales"].mean(),
        data["Global_Sales"].max()
    ]
})
kpi.to_csv("hasil_analisis/kpi.csv", index=False)

# 5. Pengelompokan
for kolom in ["Genre", "Platform", "Publisher"]:
    hasil = data.groupby(kolom)["Global_Sales"].agg(
        ["sum", "mean"]
    ).sort_values("sum", ascending=False)

    hasil.to_csv(f"hasil_analisis/{kolom}.csv")

# 6. Analisis Tren dan Peringkat
tren = data.groupby("Tahun")["Global_Sales"].sum().reset_index()
tren["Pertumbuhan"] = tren["Global_Sales"].pct_change() * 100
tren.to_csv("hasil_analisis/tren_tahunan.csv", index=False)

tertinggi = data.nlargest(10, "Global_Sales")
tertinggi.to_csv("hasil_analisis/top_10_game.csv", index=False)

print("Analisis data berhasil!")