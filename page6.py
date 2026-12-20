
#!/usr/bin/env python3
# Distributed under terms of the MIT license.

"""Page 6: Feedback and Suggestions."""

import streamlit as st
import requests
from datetime import datetime, timezone


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

PINK = "#C76F91"
BLUSH = "#FCE5EC"
CREAM = "#F6EFDD"
IVORY = "#FFFBF0"
NAVY = "#344054"
TEXT = "#475467"


# =========================================================
# 2. GOOGLE SHEETS CONNECTION
# =========================================================

def send_feedback(nama, rating, kategori, pesan):
    """
    Send feedback to Google Sheets through Google Apps Script.
    """

    try:
        url = st.secrets["GOOGLE_SCRIPT_URL"]

        payload = {
            "timestamp": datetime.now(
                timezone.utc
            ).astimezone().strftime("%Y-%m-%d %H:%M:%S"),
            "name": nama if nama else "Anonymous",
            "rating": rating,
            "category": kategori,
            "message": pesan
        }

        response = requests.post(
            url,
            json=payload,
            timeout=20
        )

        response.raise_for_status()

        result = response.json()

        return result.get("success", False)

    except Exception as e:
        st.error(
            "We couldn't submit your feedback. "
            "Please try again later."
        )
        return False


# =========================================================
# 3. PAGE STYLING
# =========================================================

st.html("""
<style>

.feedback-header {
    background: linear-gradient(135deg, #FCE5EC, #FFFBF0);
    border-left: 6px solid #C76F91;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 25px;
}

.feedback-header h2 {
    color: #C76F91;
    font-size: 30px;
    margin: 0 0 10px 0;
}

.feedback-header p {
    color: #475467;
    font-size: 15px;
    line-height: 1.8;
    margin: 0;
}

.feedback-note {
    background: #F6EFDD;
    border-radius: 12px;
    padding: 15px 20px;
    color: #475467;
    font-size: 13px;
    line-height: 1.7;
    margin-top: 20px;
}

div.stButton > button[kind="primaryFormSubmit"] {
    background-color: #C76F91;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

div.stButton > button[kind="primaryFormSubmit"]:hover {
    background-color: #AD587B;
    color: white;
}

</style>
""")


# =========================================================
# 4. PAGE HEADER
# =========================================================

st.title("Feedback & Suggestions")

st.caption(
    "Your thoughts help us make Indonesia Economic Landscape better."
)

st.html("""
<div class="feedback-header">
    <h2>We'd Love to Hear From You!</h2>
    <p>
        Whether you have a suggestion, criticism, or have found
        something that needs improvement, we would love to hear it.
        Your feedback helps us create a better experience for everyone.
    </p>
</div>
""")


# =========================================================
# 5. FEEDBACK FORM
# =========================================================

st.subheader("Share Your Thoughts")

st.write(
    "Tell us about your experience using our platform."
)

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
        height=160
    )

    st.caption(
        "Please provide constructive feedback to help us improve."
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


# =========================================================
# 6. FOOTER
# =========================================================

st.html("""
<div class="feedback-note">
    <strong style="color:#C76F91;">
        Every suggestion matters!
    </strong>
    <br>
    Thank you for taking the time to share your thoughts.
    Your feedback is valuable to our team and helps us improve
    Indonesia Economic Landscape.
</div>
""")
