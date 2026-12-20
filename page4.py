
"""Page 4: Member Profile."""

import streamlit as st

ANGGOTA = [
    {
        "nama": "Alya Ghaniya Denita",
        "nim": "021002405010",
        "bagian": "Page 1: Home & Market Overview",
        "foto": "alya.jpeg"
    },
    {
        "nama": "Nasywa Amalia",
        "nim": "021002405025",
        "bagian": "Page 2: Data & Charts",
        "foto": "nasywa.jpeg"
    },
    {
        "nama": "Faghifari Algebra Santoso",
        "nim": "021002405028",
        "bagian": "Page 3: Data Comparison",
        "foto": "gibran.jpeg"
    },
    {
        "nama": "Abid Izzan Bahrillana",
        "nim": "021002405029",
        "bagian": "Page 4: Member Profile",
        "foto": "izzan.jpeg"
    },
]

# ==================================================
# PAGE SPACING
# ==================================================

st.html("""
<style>
    .block-container {
        padding-top: 2rem !important;
    }
</style>
""")

# ==================================================
# HEADER
# ==================================================

st.title("Meet Our Team!")

st.caption("Group 3 | 4 Members")

# ==================================================
# SLOGAN
# ==================================================

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        margin:10px 0 25px 0;
        background-color:#FCE5EC;
        border-radius:12px;
        border-left:5px solid #C76F91;
    ">
        <p style="
            color:#C76F91;
            font-size:19px;
            font-weight:600;
            font-style:italic;
            margin:0;
            letter-spacing:0.5px;
        ">
            "Together, we explore. Together, we innovate."
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==================================================
# WHY SEY-SAPI?
# ==================================================

st.html("""
<div style="
    background: linear-gradient(135deg, #FFFBF0 0%, #FCE5EC 100%);
    border: 1px solid #EBCAD5;
    border-left: 6px solid #C76F91;
    border-radius: 18px;
    padding: 30px 38px;
    margin: 10px 0 32px 0;
">

    <h3 style="
        color: #C76F91;
        text-align: center;
        font-size: 25px;
        font-weight: 700;
        margin-top: 0;
        margin-bottom: 22px;
    ">
        Why SEY-SAPI?
    </h3>

    <h4 style="
        color: #344054;
        text-align: center;
        font-size: 21px;
        line-height: 1.6;
        font-weight: 700;
        margin-bottom: 22px;
    ">
        Statistical Exploration of Yearly Economic and Financial Trends
        – Sectoral Analysis, Performance, and Insights
    </h4>

    <p style="
        color: #475467;
        text-align: justify;
        font-size: 15px;
        line-height: 1.9;
        margin-bottom: 16px;
    ">
        SEY-SAPI represents our team's approach to exploring
        economic and financial trends through statistical analysis.
        The name reflects our focus on understanding yearly economic
        developments, examining sectoral performance, and uncovering
        meaningful insights from data.
    </p>

    <p style="
        color: #475467;
        text-align: justify;
        font-size: 15px;
        line-height: 1.9;
        margin-bottom: 0;
    ">
        More than just a repository name, SEY-SAPI represents our
        shared commitment to transforming data into meaningful
        information. Through this project, we aim to present
        Indonesia's economic landscape in a structured, informative,
        and accessible way.
    </p>

</div>
""")

# ==================================================
# TEAM MEMBERS
# ==================================================

st.subheader("The People Behind the Project")

for kolom, a in zip(st.columns(4), ANGGOTA):

    with kolom, st.container(border=True):

        if a["foto"]:
            st.image(a["foto"], use_container_width=True)

        else:
            inisial = "".join(
                x[0] for x in a["nama"].split()[:2]
            ).upper()

            st.markdown(
                f"""
                <div style="
                    width:84px;
                    height:84px;
                    border-radius:50%;
                    background:#C76F91;
                    color:#FFFFFF;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    font-size:28px;
                    font-weight:600;
                    margin:0 auto 12px;
                ">
                    {inisial}
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown(
            f"""
            <div style="text-align:center; color:#344054;">
                <b>{a['nama']}</b><br>
                <small>Student ID: {a['nim']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
            <div style="
                text-align:center;
                margin-top:8px;
                color:#C76F91;
            ">
                <small>{a['bagian']}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )
