from pathlib import Path

import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi untuk memantau penjualan")

file_csv = Path(__file__).with_name("penjualan_kantin.csv")
if not file_csv.is_file():
    st.error(f"File data tidak ditemukan: {file_csv}")
    st.stop()

data = pd.read_csv(file_csv, parse_dates=["tanggal"])

if data.empty:
    st.warning("File data penjualan masih kosong.")
    st.stop()

data["omzet"] = data["harga_satuan"] * data["jumlah"]

periode = st.sidebar.date_input(
    "Pilih Periode Tanggal",
    value=(data["tanggal"].min().date(), data["tanggal"].max().date()),
)

if len(periode) != 2:
    st.info("Silakan pilih periode tanggal yang valid.")
    st.stop()

data = data[
    data["tanggal"].dt.date.between(periode[0], periode[1])
]

if data.empty:
    st.warning("Tidak ada data penjualan pada periode ini.")
    st.stop()

kolom1, kolom2 = st.columns(2)
omzet = f"Rp {data['omzet'].sum():,.0f}".replace(",", ".")

kolom1.metric("Omzet Penjualan", omzet)
kolom2.metric("Jumlah Penjualan", f"{data['jumlah'].sum()} unit")

st.subheader("Omzet per Hari")
omzet_harian = data.groupby("tanggal")["omzet"].sum()
st.line_chart(omzet_harian)

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)
