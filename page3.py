
#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyleft © 2026 Anung <anung@trisakti.ac.id>
# Distributed under terms of the MIT license.

"""Page 3: Market Performance Comparison."""

import pandas as pd
import requests
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go


# =========================================================
# 1. COLOR PALETTE
# =========================================================

NAVY = "#344054"
PINK = "#C76F91"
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

    Stock indices: Yahoo Finance.
    Cryptocurrencies: CoinGecko (USD).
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

        response = requests.get(
            url,
            params={
                "vs_currency": "usd",
                "days": hari,
                "interval": "daily"
            },
            timeout=15
        )

        response.raise_for_status()

        df = pd.DataFrame(
            response.json()["prices"],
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
# 5. PAGE TITLE
# =========================================================

st.title("Market Performance Comparison")

st.markdown(
    """
    <p style="color:#344054;">
    Compare the performance of stock indices and
    cryptocurrencies across different periods.
    </p>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 6. CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    h1, h2, h3, p, label {
        color: #344054 !important;
    }

    .stMultiSelect [data-baseweb="tag"] {
        background-color: #344054 !important;
        color: #FFFFFF !important;
        border: 1px solid #344054 !important;
    }

    .stMultiSelect [data-baseweb="tag"] span {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }

    .stMultiSelect [data-baseweb="tag"] svg {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# 7. FILTERS
# =========================================================

hari = st.select_slider(
    "Time Period (Days)",
    options=[7, 14, 30, 60, 90],
    value=7
)

pilih_indeks = st.multiselect(
    "Stock Indices",
    list(INDEKS),
    default=list(INDEKS)
)

pilih_kripto = st.multiselect(
    "Cryptocurrencies",
    list(KRIPTO),
    default=list(KRIPTO)
)


# =========================================================
# 8. DATA PROCESSING
# =========================================================

baris = []

for nama, group in (
    [(n, "Stock Index") for n in pilih_indeks]
    + [(n, "Cryptocurrency") for n in pilih_kripto]
):

    df = riwayat(nama, hari)

    if len(df) >= 2:

        baris.append({
            "asset": nama,
            "category": group,
            "return": (
                df["price"].iloc[-1]
                / df["price"].iloc[0] - 1
            ) * 100
        })


hasil = pd.DataFrame(baris)


if hasil.empty:

    st.info(
        "Please select at least one asset "
        "or check your internet connection."
    )

    st.stop()


# =========================================================
# 9. BAR CHART
# =========================================================

warna = [
    BRICK if r < 0 else (
        NAVY if k == "Stock Index" else PINK
    )
    for r, k in zip(
        hasil["return"],
        hasil["category"]
    )
]


fig = go.Figure(
    go.Bar(
        x=hasil["asset"],
        y=hasil["return"],
        marker_color=warna,
        text=[
            persen(r)
            for r in hasil["return"]
        ],
        textposition="outside",
        textfont=dict(color=NAVY)
    )
)


fig.update_layout(
    height=380,
    margin=dict(
        l=0,
        r=0,
        t=20,
        b=0
    ),
    plot_bgcolor=CREAM,
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(color=NAVY),

    yaxis=dict(
        title=f"{hari}-Day Percentage Change (%)",
        color=NAVY,
        gridcolor="#E5DDCE",
        zerolinecolor="#D9CFB4"
    ),

    xaxis=dict(
        color=NAVY
    ),

    showlegend=False
)


st.plotly_chart(
    fig,
    use_container_width=True
)


st.caption(
    "Dark Slate = Stock Indices | "
    "Dusty Pink = Cryptocurrencies | "
    "Brick Red = Negative Performance"
)


# =========================================================
# 10. PERFORMANCE SUMMARY
# =========================================================

rata = hasil.groupby("category")["return"].mean()

k1, k2, k3 = st.columns(3)


k1.metric(
    "Average Cryptocurrency Return",
    persen(rata["Cryptocurrency"])
    if "Cryptocurrency" in rata else "-"
)


k2.metric(
    "Average Stock Index Return",
    persen(rata["Stock Index"])
    if "Stock Index" in rata else "-"
)


terburuk = hasil.loc[
    hasil["return"].idxmin()
]


k3.metric(
    "Largest Decline",
    terburuk["asset"],
    persen(terburuk["return"])
)
