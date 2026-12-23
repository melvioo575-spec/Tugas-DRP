import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================
# 1. KONFIGURASI DASHBOARD
# ==========================================

st.set_page_config(
    page_title="Dashboard Video Game Sales",
    page_icon="🎮",
    layout="wide"
)

st.title("🎮 Dashboard Analisis Video Game Sales")

st.write(
    "Dashboard ini digunakan untuk menganalisis "
    "penjualan video game berdasarkan genre, "
    "platform, publisher, dan tahun."
)

# ==========================================
# 2. MEMBACA DATASET
# ==========================================

@st.cache_data
def load_data():

    lokasi_file = (
        Path(__file__).parent
        / "data"
        / "02_standarisasi_teks.csv"
    )

    if not lokasi_file.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan di: {lokasi_file}"
        )

    df = pd.read_csv(
        lokasi_file,
        encoding="utf-8-sig"
    )

    # Menghilangkan spasi pada nama kolom
    df.columns = df.columns.str.strip()

    return df


try:
    df = load_data()

except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()


# ==========================================
# 3. MEMERIKSA KOLOM DATASET
# ==========================================

kolom_wajib = [
    "Genre",
    "Platform",
    "Publisher",
    "Year",
    "Global_Sales"
]

kolom_hilang = [
    kolom for kolom in kolom_wajib
    if kolom not in df.columns
]

if kolom_hilang:
    st.error(
        f"Kolom berikut tidak ditemukan: {kolom_hilang}"
    )

    st.write("Kolom yang tersedia pada dataset:")
    st.write(df.columns.tolist())

    st.stop()


# ==========================================
# 4. MEMBERSIHKAN TIPE DATA
# ==========================================

df["Year"] = pd.to_numeric(
    df["Year"],
    errors="coerce"
)

df["Global_Sales"] = pd.to_numeric(
    df["Global_Sales"],
    errors="coerce"
)

df["Genre"] = df["Genre"].fillna(
    "Tidak diketahui"
)

df["Platform"] = df["Platform"].fillna(
    "Tidak diketahui"
)

df["Publisher"] = df["Publisher"].fillna(
    "Tidak diketahui"
)

df["Global_Sales"] = df["Global_Sales"].fillna(0)


# ==========================================
# 5. FILTER INTERAKTIF
# ==========================================

st.sidebar.header("🔎 Filter Data")

genre_list = sorted(
    df["Genre"].unique().tolist()
)

platform_list = sorted(
    df["Platform"].unique().tolist()
)

publisher_list = sorted(
    df["Publisher"].unique().tolist()
)

genre = st.sidebar.multiselect(
    "Pilih Genre",
    options=genre_list,
    default=genre_list
)

platform = st.sidebar.multiselect(
    "Pilih Platform",
    options=platform_list,
    default=platform_list
)

publisher = st.sidebar.multiselect(
    "Pilih Publisher",
    options=publisher_list,
    default=publisher_list
)

# Filter tahun
tahun_valid = df["Year"].dropna()

if len(tahun_valid) > 0:

    tahun_min = int(tahun_valid.min())
    tahun_max = int(tahun_valid.max())

    if tahun_min < tahun_max:

        tahun = st.sidebar.slider(
            "Rentang Tahun",
            min_value=tahun_min,
            max_value=tahun_max,
            value=(tahun_min, tahun_max)
        )

    else:
        tahun = (tahun_min, tahun_max)

else:
    tahun = None


# ==========================================
# 6. MENERAPKAN FILTER
# ==========================================

data = df[
    df["Genre"].isin(genre)
    & df["Platform"].isin(platform)
    & df["Publisher"].isin(publisher)
].copy()

if tahun is not None:

    data = data[
        data["Year"].between(
            tahun[0],
            tahun[1]
        )
    ]


# ==========================================
# 7. KPI
# ==========================================

st.subheader("📊 Ringkasan Statistik")

if data.empty:

    st.warning(
        "Tidak ada data yang sesuai dengan filter."
    )

    st.stop()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Jumlah Game",
    f"{len(data):,}"
)

col2.metric(
    "Total Penjualan Global",
    f"{data['Global_Sales'].sum():,.2f} juta"
)

col3.metric(
    "Rata-rata Penjualan Global",
    f"{data['Global_Sales'].mean():.3f} juta"
)

col4.metric(
    "Jumlah Genre",
    data["Genre"].nunique()
)

st.divider()


# ==========================================
# 8. GRAFIK PENJUALAN BERDASARKAN GENRE
# ==========================================

st.subheader(
    "1. Genre Apa yang Memiliki Penjualan Tertinggi?"
)

genre_sales = data.groupby(
    "Genre"
)["Global_Sales"].sum().sort_values(
    ascending=False
)

st.bar_chart(genre_sales)

if not genre_sales.empty:

    st.write(
        "Genre dengan penjualan tertinggi adalah "
        f"**{genre_sales.index[0]}**, dengan total "
        f"{genre_sales.iloc[0]:,.2f} juta unit."
    )


# ==========================================
# 9. GRAFIK PENJUALAN BERDASARKAN PLATFORM
# ==========================================

st.subheader(
    "2. Platform Apa yang Memiliki Penjualan Tertinggi?"
)

platform_sales = data.groupby(
    "Platform"
)["Global_Sales"].sum().sort_values(
    ascending=False
)

st.bar_chart(platform_sales)

if not platform_sales.empty:

    st.write(
        "Platform dengan penjualan tertinggi adalah "
        f"**{platform_sales.index[0]}**, dengan total "
        f"{platform_sales.iloc[0]:,.2f} juta unit."
    )


# ==========================================
# 10. GRAFIK TREN PENJUALAN PER TAHUN
# ==========================================

st.subheader(
    "3. Bagaimana Tren Penjualan Video Game per Tahun?"
)

year_sales = data.dropna(
    subset=["Year"]
).groupby(
    "Year"
)["Global_Sales"].sum().sort_index()

if not year_sales.empty:

    year_sales.index = year_sales.index.astype(int)

    st.line_chart(year_sales)

else:

    st.info(
        "Data tahun tidak tersedia untuk ditampilkan."
    )


# ==========================================
# 11. GRAFIK PENJUALAN PUBLISHER
# ==========================================

st.subheader(
    "4. Publisher Apa yang Memiliki Penjualan Tertinggi?"
)

publisher_sales = data.groupby(
    "Publisher"
)["Global_Sales"].sum().sort_values(
    ascending=False
).head(10)

st.bar_chart(publisher_sales)

if not publisher_sales.empty:

    st.write(
        "Publisher dengan penjualan tertinggi adalah "
        f"**{publisher_sales.index[0]}**, dengan total "
        f"{publisher_sales.iloc[0]:,.2f} juta unit."
    )


# ==========================================
# 12. MENAMPILKAN DATASET
# ==========================================

st.subheader("📋 Dataset Hasil Preprocessing")

st.write(
    f"Jumlah data setelah filter: {len(data):,} baris"
)

st.dataframe(
    data,
    use_container_width=True
)


# ==========================================
# 13. DOWNLOAD DATA
# ==========================================

st.download_button(
    label="Download Dataset Hasil Filter",
    data=data.to_csv(
        index=False
    ).encode("utf-8"),
    file_name="vgsales_filtered.csv",
    mime="text/csv"
)

st.success(
    "Dashboard berhasil menampilkan data."
)