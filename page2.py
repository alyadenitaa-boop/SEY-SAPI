
#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Distributed under terms of the MIT license.

"""Page 2: Single Asset Price Data and Charts."""

import pandas as pd
import requests
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from io import BytesIO


# =========================================================
# 1. COLOR PALETTE
# =========================================================

NAVY = "#14213D"
BIRU = "#5B6FAE"
BRICK = "#A8432F"
CREAM = "#FFFBF0"


# =========================================================
# 2. ASSET CONFIGURATION
# =========================================================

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


# =========================================================
# 3. DATA RETRIEVAL
# =========================================================

@st.cache_data(ttl=60)
def riwayat(nama, hari=30):
    """
    Retrieve daily asset prices.

    Columns: date, price.
    Stock indices from Yahoo Finance.
    Cryptocurrencies from CoinGecko (USD).
    """

    try:

        if nama in INDEKS:

            df = yf.Ticker(INDEKS[nama]).history(
                period=f"{hari + 10}d"
            )

            df = (
                df["Close"]
                .dropna()
                .tail(hari)
                .reset_index()
            )

            df.columns = ["date", "price"]

            df["date"] = pd.to_datetime(
                df["date"]
            ).dt.tz_localize(None)

            return df

        url = (
            f"https://api.coingecko.com/api/v3/"
            f"coins/{KRIPTO[nama]}/market_chart"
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
            columns=["date", "price"]
        )

        df["date"] = pd.to_datetime(
            df["date"], unit="ms"
        )

        return df

    except Exception:
        return pd.DataFrame(
            columns=["date", "price"]
        )


# =========================================================
# 4. FORMATTING FUNCTIONS
# =========================================================

def format_harga(nama, nilai):

    text = (
        f"{nilai:,.0f}"
        if nilai >= 100
        else f"{nilai:,.2f}"
    )

    text = (
        text.replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return (
        text
        if nama in INDEKS
        else f"US$ {text}"
    )


def persen(x):
    return f"{x:+.2f}%"


# =========================================================
# 5. DOWNLOAD FUNCTIONS
# =========================================================

def buat_excel(df):
    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name="Asset Price Data",
            index=False
        )

    output.seek(0)

    return output.getvalue()


# =========================================================
# 6. PAGE TITLE
# =========================================================

st.title("Asset Price Data and Charts")

st.caption(
    "Explore historical price movements of stock indices "
    "and cryptocurrencies."
)


# =========================================================
# 7. FILTERS
# =========================================================

kiri, tengah, kanan = st.columns(3)

kelompok = kiri.radio(
    "Asset Category",
    ["Stock Indices", "Cryptocurrencies"],
    horizontal=True
)

aset = tengah.selectbox(
    "Select Asset",
    list(INDEKS)
    if kelompok == "Stock Indices"
    else list(KRIPTO)
)

hari = kanan.select_slider(
    "Time Period (Days)",
    options=[7, 14, 30, 60, 90],
    value=30
)


# =========================================================
# 8. DATA PROCESSING
# =========================================================

df = riwayat(aset, hari)

if df.empty:

    st.warning(
        "Data could not be retrieved. "
        "Please check your internet connection and refresh the page."
    )

    st.stop()


# =========================================================
# 9. PERFORMANCE SUMMARY
# =========================================================

awal = df["price"].iloc[0]
akhir = df["price"].iloc[-1]

c1, c2, c3 = st.columns(3)

c1.metric(
    "Latest Price",
    format_harga(aset, akhir)
)

c2.metric(
    f"{hari}-Day Change",
    persen((akhir / awal - 1) * 100)
)

c3.metric(
    "Highest Price",
    format_harga(aset, df["price"].max())
)


# =========================================================
# 10. PRICE TREND CHART
# =========================================================

fig = go.Figure()

fig.add_scatter(
    x=df["date"],
    y=df["price"],
    mode="lines",
    fill="tozeroy",
    line=dict(
        color=NAVY,
        width=3
    ),
    fillcolor="rgba(20,33,61,0.10)"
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
    showlegend=False,
    font=dict(color=NAVY),
    xaxis=dict(
        title="Date",
        color=NAVY
    ),
    yaxis=dict(
        title="Price",
        color=NAVY
    )
)

fig.update_yaxes(
    range=[
        df["price"].min() * 0.98,
        df["price"].max() * 1.02
    ]
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# =========================================================
# 11. DATA TABLE
# =========================================================

st.subheader("Historical Price Data")

tabel = (
    df.assign(
        date=df["date"].dt.strftime("%d %b %Y")
    )
    .rename(
        columns={
            "date": "Date",
            "price": "Price"
        }
    )
)

with st.expander("View Data Table"):

    st.dataframe(
        tabel,
        hide_index=True,
        use_container_width=True
    )


# =========================================================
# 12. DOWNLOAD OPTIONS
# =========================================================

st.subheader("Download Data")

st.caption(
    f"Download {aset} historical price data "
    f"for the selected {hari}-day period."
)

col1, col2, col3 = st.columns(3)

with col1:

    st.download_button(
        label="Download CSV",
        data=tabel.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name=f"{aset}_{hari}_days.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    st.download_button(
        label="Download Excel",
        data=buat_excel(tabel),
        file_name=f"{aset}_{hari}_days.xlsx",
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
            file_name=f"{aset}_{hari}_days_chart.png",
            mime="image/png",
            use_container_width=True
        )

    except Exception:

        st.caption(
            "PNG export requires Kaleido support."
        )
