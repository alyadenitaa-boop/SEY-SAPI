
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
from io import BytesIO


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
            sheet_name="Performance Comparison",
            index=False
        )

    output.seek(0)

    return output.getvalue()


# =========================================================
# 6. PAGE TITLE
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
# 7. CUSTOM CSS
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
# 8. FILTERS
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
# 9. DATA PROCESSING
# =========================================================

baris = []

for nama, group in (
    [(n, "Stock Index") for n in pilih_indeks]
    + [(n, "Cryptocurrency") for n in pilih_kripto]
):

    df = riwayat(nama, hari)

    if len(df) >= 2:

        harga_awal = df["price"].iloc[0]
        harga_akhir = df["price"].iloc[-1]

        perubahan = (
            (harga_akhir / harga_awal) - 1
        ) * 100

        baris.append({
            "Asset": nama,
            "Category": group,
            "Initial Price": harga_awal,
            "Latest Price": harga_akhir,
            "Percentage Change (%)": perubahan
        })


hasil = pd.DataFrame(baris)


if hasil.empty:

    st.info(
        "Please select at least one asset "
        "or check your internet connection."
    )

    st.stop()


# =========================================================
# 10. BAR CHART
# =========================================================

warna = [
    BRICK if r < 0 else (
        NAVY if k == "Stock Index" else PINK
    )
    for r, k in zip(
        hasil["Percentage Change (%)"],
        hasil["Category"]
    )
]


fig = go.Figure(
    go.Bar(
        x=hasil["Asset"],
        y=hasil["Percentage Change (%)"],
        marker_color=warna,
        text=[
            persen(r)
            for r in hasil["Percentage Change (%)"]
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
# 11. PERFORMANCE SUMMARY
# =========================================================

rata = hasil.groupby("Category")[
    "Percentage Change (%)"
].mean()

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
    hasil["Percentage Change (%)"].idxmin()
]


k3.metric(
    "Largest Decline",
    terburuk["Asset"],
    persen(terburuk["Percentage Change (%)"])
)


# =========================================================
# 12. COMPARISON DATA TABLE
# =========================================================

st.subheader("Performance Comparison Data")

tabel = hasil.copy()

tabel["Initial Price"] = tabel.apply(
    lambda row: format_harga(
        row["Asset"],
        row["Initial Price"]
    ),
    axis=1
)

tabel["Latest Price"] = tabel.apply(
    lambda row: format_harga(
        row["Asset"],
        row["Latest Price"]
    ),
    axis=1
)

tabel["Percentage Change (%)"] = tabel[
    "Percentage Change (%)"
].apply(persen)

st.dataframe(
    tabel,
    hide_index=True,
    use_container_width=True
)


# =========================================================
# 13. DOWNLOAD OPTIONS
# =========================================================

st.subheader("Download Comparison Results")

st.caption(
    "Download the comparison results based on "
    "your selected assets and time period."
)

col1, col2, col3 = st.columns(3)


with col1:

    st.download_button(
        label="Download CSV",
        data=hasil.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name=f"market_comparison_{hari}_days.csv",
        mime="text/csv",
        use_container_width=True
    )


with col2:

    st.download_button(
        label="Download Excel",
        data=buat_excel(hasil),
        file_name=f"market_comparison_{hari}_days.xlsx",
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
            file_name=f"market_comparison_{hari}_days.png",
            mime="image/png",
            use_container_width=True
        )

    except Exception:

        st.caption(
            "PNG export requires Kaleido support."
        )
