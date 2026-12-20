
"""Page 4: Member Profile and Feedback."""

import streamlit as st
import requests
from datetime import datetime
from zoneinfo import ZoneInfo


# ==================================================
# 1. TEAM MEMBERS
# ==================================================

ANGGOTA = [
    {
        "nama": "Alya Ghaniya Denita (Leader)",
        "nim": "021002405010",
        "bagian": "Page 1 & 2: Home & Market Overview",
        "foto": "alya.jpeg"
    },
    {
        "nama": "Nasywa Amalia",
        "nim": "021002405025",
        "bagian": "Page 3: Data & Charts",
        "foto": "nasywa.jpeg"
    },
    {
        "nama": "Faghifari Algebra Santoso",
        "nim": "021002405028",
        "bagian": "Page 4: Data Comparison",
        "foto": "gibran.jpeg"
    },
    {
        "nama": "Muhammad Abid Izzan Bahrillana",
        "nim": "021002405029",
        "bagian": "Page 5: Member Profile",
        "foto": "izzan.jpeg"
    },
]


# ==================================================
# 2. GOOGLE SHEETS CONNECTION
# ==================================================

def send_feedback(nama, rating, kategori, pesan):

    try:
        url = st.secrets["GOOGLE_SCRIPT_URL"]

        payload = {
            "timestamp": datetime.now(
                ZoneInfo("Asia/Jakarta")
            ).strftime("%Y-%m-%d %H:%M:%S"),
            "name": nama if nama else "Anonymous",
            "rating": rating,
            "category": kategori,
            "message": pesan
        }

        response = requests.post(
            url,
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        try:
            result = response.json()
            return result.get("success", False)

        except ValueError:
            # Apps Script may redirect its response.
            # A successful HTTP response is treated as submitted.
            return response.status_code == 200

    except KeyError:
        st.error(
            "Google Sheets connection is not configured yet. "
            "Please add GOOGLE_SCRIPT_URL to Streamlit Secrets."
        )
        return False

    except requests.RequestException:
        st.error(
            "We couldn't submit your feedback. "
            "Please try again later."
        )
        return False


# ==================================================
# 3. HEADER
# ==================================================

st.title("Meet Our Team!")

st.caption("Group 3 | 4 Members")


# ==================================================
# 4. SLOGAN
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
# 5. WHY SEY-SAPI?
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
        Why SEY-SAPI❓
    </h3>

    <h4 style="
        color: #344054;
        text-align: center;
        font-size: 21px;
        line-height: 1.6;
        font-weight: 700;
        margin-bottom: 22px;
    ">
        🔎 Statistical Exploration of Yearly Economic
        ─── · Sectoral Analysis, Performance, and Insights 🔎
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
# 6. TEAM MEMBERS
# ==================================================

st.subheader("The People Behind the Project")

for kolom, a in zip(st.columns(4), ANGGOTA):

    with kolom, st.container(border=True):

        if a["foto"]:
            st.image(
                a["foto"],
                use_container_width=True
            )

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


# ==================================================
# 7. FEEDBACK SECTION
# ==================================================

st.divider()

st.html("""
<div style="
    background: linear-gradient(135deg, #FCE5EC 0%, #FFFBF0 100%);
    border: 1px solid #EBCAD5;
    border-left: 6px solid #C76F91;
    border-radius: 18px;
    padding: 25px 30px;
    margin: 15px 0 25px 0;
">

    <h2 style="
        color: #C76F91;
        text-align: center;
        font-size: 27px;
        margin-top: 0;
        margin-bottom: 12px;
    ">
        We'd Love to Hear From You!
    </h2>

    <p style="
        color: #475467;
        text-align: center;
        font-size: 15px;
        line-height: 1.8;
        margin-bottom: 0;
    ">
        Your thoughts and suggestions matter to us.
        Share your experience and help us improve
        Indonesia Economic Landscape.
    </p>

</div>
""")

st.subheader("Share Your Thoughts")

st.caption(
    "We appreciate your time and honest feedback."
)


# ==================================================
# 8. FEEDBACK FORM
# ==================================================

with st.form("feedback_form", clear_on_submit=True):

    nama = st.text_input(
        "Your Name (Optional)",
        placeholder="Enter your name or leave it blank"
    )

    rating = st.radio(
        "How was your experience?",
        ["Poor", "Okay", "Good", "Great"],
        horizontal=True
    )

    kategori = st.selectbox(
        "Feedback Category",
        [
            "Suggestion",
            "Criticism",
            "Bug Report",
            "Other"
        ]
    )

    pesan = st.text_area(
        "Your Feedback",
        placeholder=(
            "Write your criticism, suggestions, "
            "or ideas here..."
        ),
        height=150
    )

    st.caption(
        "Your name is optional. You can submit feedback anonymously."
    )

    submitted = st.form_submit_button(
        "Submit Feedback",
        type="primary",
        use_container_width=True
    )

    if submitted:

        if not pesan.strip():

            st.warning(
                "Please write your feedback before submitting."
            )

        else:

            with st.spinner("Submitting your feedback..."):

                success = send_feedback(
                    nama.strip(),
                    rating,
                    kategori,
                    pesan.strip()
                )

            if success:

                st.success(
                    "Thank you! Your feedback has been submitted successfully."
                )

                st.balloons()


# ==================================================
# 9. FOOTER
# ==================================================

st.html("""
<div style="
    background-color: #F6EFDD;
    border-radius: 12px;
    padding: 18px;
    text-align: center;
    margin-top: 25px;
">

    <p style="
        color: #C76F91;
        font-size: 15px;
        font-weight: 600;
        margin-bottom: 5px;
    ">
        Every Suggestion Matters!
    </p>

    <p style="
        color: #475467;
        font-size: 13px;
        margin: 0;
    ">
        Thank you for being part of our journey.
        <br>
        SEY-SAPI | Indonesia Economic Landscape
    </p>

</div>
""")
