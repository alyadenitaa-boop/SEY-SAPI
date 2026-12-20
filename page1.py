
#! /usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# 2026-11-19 13:33
# Distributed under terms of the MIT license.

import pandas as pd
import requests
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from io import BytesIO

NAVY, BIRU, BRICK, CREAM = "#14213D", "#5B6FAE", "#A8432F", "#FFFBF0"

INDEKS = {
    "IHSG": "^JKSE",
    "S&P 500": "^GSPC",
    "Nikkei 225": "^N225",
    "Hang Seng": "^HSI"
}

KRIPTO = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "BNB": "binancecoin"
}


@st.cache_data(ttl=60)
def riwayat(nama, hari=30):
    """Harga harian satu aset. Kolom: tanggal, harga."""
    try:
        if nama in INDEKS:
            df = yf.Ticker(INDEKS[nama]).history(
                period=f"{hari + 10}d"
            )
            df = df["Close"].dropna().tail(hari).reset_index()
            df.columns = ["tanggal", "harga"]
            df["tanggal"] = pd.to_datetime(
                df["tanggal"]
            ).dt.tz_localize(None)
            return df

        url = (
            f"https://api.coingecko.com/api/v3/coins/"
            f"{KRIPTO[nama]}/market_chart"
        )

        r = requests.get(
            url,
            params={
                "vs_currency": "usd",
                "days": hari,
                "interval": "daily"
            },
            timeout=15
        )

        r.raise_for_status()

        df = pd.DataFrame(
            r.json()["prices"],
            columns=["tanggal", "harga"]
        )

        df["tanggal"] = pd.to_datetime(
            df["tanggal"], unit="ms"
        )

        return df

    except Exception:
        return pd.DataFrame(
            columns=["tanggal", "harga"]
        )


def format_harga(nama, nilai):
    teks = (
        f"{nilai:,.0f}"
        if nilai >= 100
        else f"{nilai:,.2f}"
    )

    teks = (
        teks.replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return teks if nama in INDEKS else f"US$ {teks}"


def persen(x):
    return f"{x:+.2f}%".replace(".", ",")


# ==================================================
# DOWNLOAD FUNCTIONS
# ==================================================

def buat_excel(dataframes):
    """Menggabungkan beberapa dataset ke dalam satu file Excel."""
    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:
        for nama, df in dataframes.items():
            if not df.empty:
                df.to_excel(
                    writer,
                    sheet_name=nama[:31],
                    index=False
                )

    output.seek(0)
    return output.getvalue()


def buat_csv(df):
    return df.to_csv(
        index=False
    ).encode("utf-8-sig")


# ==================================================
# PAGE HEADER
# ==================================================

st.title("Today's Market")

st.caption(
    "Stock market and cryptocurrency indices. "
    "Data is cached for 60 seconds."
)

if st.button("Refresh Data"):
    st.cache_data.clear()
    st.rerun()


# ==================================================
# MARKET SUMMARY
# ==================================================

st.subheader("Market Highlights")

ringkasan = []

for kolom, nama in zip(
    st.columns(4),
    ["IHSG", "S&P 500", "BTC", "ETH"]
):
    df = riwayat(nama, 7)

    with kolom, st.container(border=True):

        if len(df) < 2:
            st.metric(
                nama,
                "-",
                "Data unavailable"
            )

        else:
            akhir = df["harga"].iloc[-1]
            awal = df["harga"].iloc[-2]

            perubahan = (akhir / awal - 1) * 100

            st.metric(
                nama,
                format_harga(nama, akhir),
                persen(perubahan)
            )

            ringkasan.append({
                "Asset": nama,
                "Latest Price": akhir,
                "Daily Change (%)": perubahan
            })


# ==================================================
# DOWNLOAD MARKET SUMMARY
# ==================================================

if ringkasan:
    df_ringkasan = pd.DataFrame(ringkasan)

    st.download_button(
        label="Download Market Summary (CSV)",
        data=buat_csv(df_ringkasan),
        file_name="market_summary.csv",
        mime="text/csv"
    )


# ==================================================
# IHSG AND BITCOIN CHART
# ==================================================

st.subheader("IHSG and Bitcoin: Last 30 Days")

st.caption(
    "Initial index = 100, allowing two assets "
    "with different scales to be compared."
)

a = riwayat("IHSG", 30)
b = riwayat("BTC", 30)

if a.empty or b.empty:

    st.warning(
        "Data could not be retrieved. "
        "Please check your internet connection "
        "and refresh the data."
    )

else:

    fig = go.Figure()

    for nama, df, warna in [
        ("IHSG", a, NAVY),
        ("BTC", b, BIRU)
    ]:

        fig.add_scatter(
            x=df["tanggal"],
            y=df["harga"] / df["harga"].iloc[0] * 100,
            name=nama,
            mode="lines",
            line=dict(
                color=warna,
                width=3
            )
        )

    fig.update_layout(
        height=360,
        margin=dict(
            l=0,
            r=0,
            t=10,
            b=0
        ),
        plot_bgcolor=CREAM,
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(
            orientation="h",
            y=1.1
        ),
        yaxis_title="Index (Initial = 100)",
        xaxis_title="Date"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ==================================================
    # DOWNLOAD CHART DATA
    # ==================================================

    data_ihsg = a.copy()
    data_btc = b.copy()

    data_ihsg["Asset"] = "IHSG"
    data_btc["Asset"] = "BTC"

    data_gabungan = pd.concat(
        [data_ihsg, data_btc],
        ignore_index=True
    )

    data_gabungan["Normalized Index"] = (
        data_gabungan.groupby("Asset")["harga"]
        .transform(lambda x: x / x.iloc[0] * 100)
    )

    data_gabungan = data_gabungan[
        ["tanggal", "Asset", "harga", "Normalized Index"]
    ]

    st.markdown("### Download Market Data")

    st.caption(
        "Download the historical data used in the chart."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.download_button(
            label="Download CSV",
            data=buat_csv(data_gabungan),
            file_name="ihsg_bitcoin_30days.csv",
            mime="text/csv",
            use_container_width=True
        )

    with col2:
        st.download_button(
            label="Download Excel",
            data=buat_excel({
                "IHSG": data_ihsg,
                "Bitcoin": data_btc,
                "Combined Data": data_gabungan
            }),
            file_name="ihsg_bitcoin_30days.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    with col3:
        try:
            image_bytes = fig.to_image(
                format="png",
                width=1200,
                height=600
            )

            st.download_button(
                label="Download Chart (PNG)",
                data=image_bytes,
                file_name="ihsg_bitcoin_chart.png",
                mime="image/png",
                use_container_width=True
            )

        except Exception:
            st.caption(
                "PNG export requires Kaleido support."
            )
