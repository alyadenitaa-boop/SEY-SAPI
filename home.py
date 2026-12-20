
import streamlit as st


# =========================================================
# 1. COLOR PALETTE
# =========================================================

PINK = "#C76F91"
PINK_DARK = "#AE5D7E"
CREAM = "#F6EFDD"
IVORY = "#FFFBF0"
NAVY = "#344054"
MUTED = "#89909B"
BORDER = "#D9CFB4"


# =========================================================
# 2. HTML RENDERER
# =========================================================

def render_html(content):
    st.html(content)


# =========================================================
# 3. NAVIGATION
# =========================================================

def navigate_to(page):

    routes = {
        "Market Overview": "page1.py",
        "Data and Charts": "page2.py",
        "Data Comparison": "page3.py",
        "Member Profile": "page4.py"
    }

    if page in routes:
        st.switch_page(routes[page])


# =========================================================
# 4. CUSTOM CSS
# =========================================================

render_html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --pink: #C76F91;
    --pink-dark: #AE5D7E;
    --cream: #F6EFDD;
    --ivory: #FFFBF0;
    --navy: #344054;
    --muted: #89909B;
    --border: #D9CFB4;
}

/* GENERAL */

.stApp {
    background-color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* HERO */

.hero {
    background: linear-gradient(
        120deg,
        #344054 0%,
        #795064 55%,
        #C76F91 100%
    );
    padding: 65px 55px;
    border-radius: 20px;
    min-height: 350px;
    position: relative;
    overflow: hidden;
    margin-bottom: 20px;
}

.hero::before {
    content: "";
    position: absolute;
    width: 300px;
    height: 300px;
    border: 1px solid rgba(255,255,255,.15);
    border-radius: 50%;
    right: -60px;
    top: -90px;
    box-shadow:
        0 0 0 35px rgba(255,255,255,.04),
        0 0 0 75px rgba(255,255,255,.035);
}

.hero-label {
    color: #F4D8E2;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    margin-bottom: 22px;
    position: relative;
    z-index: 1;
}

.hero h1 {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: clamp(32px, 5vw, 53px);
    font-weight: 800;
    line-height: 1.15;
    max-width: 700px;
    margin: 0 0 14px;
    position: relative;
    z-index: 1;
}

.hero-subtitle {
    color: #F2C9D8;
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 17px;
    position: relative;
    z-index: 1;
}

.hero-description {
    color: #F5EAF0;
    font-size: 14px;
    line-height: 1.9;
    max-width: 650px;
    position: relative;
    z-index: 1;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,.13);
    color: #FFFFFF;
    border: 1px solid rgba(255,255,255,.2);
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 11px;
    margin-top: 20px;
    position: relative;
    z-index: 1;
}

/* SECTION HEADINGS */

.section-label {
    color: var(--pink);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 9px;
}

.section-heading {
    color: var(--navy);
    font-family: 'Manrope', sans-serif;
    font-size: 28px;
    font-weight: 800;
    margin-bottom: 10px;
}

.section-description {
    color: #737D8B;
    font-size: 14px;
    line-height: 1.85;
    margin-bottom: 23px;
}

/* ABOUT US - EQUAL HEIGHT CARDS */

.about-card {
    background: var(--ivory);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 30px;
    height: 494px;
    min-height: 494px;
    box-sizing: border-box;
    box-shadow: 0 4px 16px rgba(52,64,84,.035);
}

.about-card h3 {
    color: var(--navy);
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 24px;
}

.about-card p {
    color: #737D8B;
    font-size: 13px;
    line-height: 1.9;
    margin: 0;
}

/* CONTENT CARDS */

.content-card {
    background: var(--ivory);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 25px;
    height: 100%;
    box-sizing: border-box;
    box-shadow: 0 4px 16px rgba(52,64,84,.035);
}

.content-card h3 {
    color: var(--navy);
    font-size: 17px;
    font-weight: 800;
    margin-bottom: 12px;
}

.content-card p {
    color: #737D8B;
    font-size: 13px;
    line-height: 1.9;
    margin: 0;
}

/* FEATURE CARDS */

.feature-card {
    background: var(--ivory);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 23px;
    min-height: 205px;
    height: 100%;
    box-sizing: border-box;
    box-shadow: 0 4px 16px rgba(52,64,84,.035);
    transition: all .25s ease;
}

.feature-card:hover {
    border-color: var(--pink);
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(52,64,84,.08);
}

.feature-icon {
    width: 46px;
    height: 46px;
    background: #F0DDE4;
    display: flex;
    justify-content: center;
    align-items: center;
    border-radius: 12px;
    font-size: 22px;
    margin-bottom: 17px;
}

.feature-card h3 {
    color: var(--navy);
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 9px;
}

.feature-card p {
    color: #737D8B;
    font-size: 13px;
    line-height: 1.75;
    margin: 0;
}

/* ADVANTAGES */

.advantage {
    background: var(--ivory);
    border: 1px solid var(--border);
    border-left: 4px solid var(--pink);
    border-radius: 10px;
    padding: 19px 21px;
    margin-bottom: 12px;
}

.advantage h4 {
    color: var(--navy);
    font-size: 15px;
    font-weight: 800;
    margin-bottom: 6px;
}

.advantage p {
    color: #737D8B;
    font-size: 13px;
    line-height: 1.7;
    margin: 0;
}

/* USER CARDS */

.user-card {
    background: var(--ivory);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 23px;
    min-height: 175px;
    height: 100%;
    box-sizing: border-box;
}

.user-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.user-card h3 {
    color: var(--navy);
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 8px;
}

.user-card p {
    color: #737D8B;
    font-size: 13px;
    line-height: 1.75;
    margin: 0;
}

/* CTA */

.cta {
    background: linear-gradient(
        120deg,
        #344054,
        #795064,
        #C76F91
    );
    padding: 43px 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 25px;
}

.cta h2 {
    color: #FFFFFF !important;
    font-family: 'Manrope', sans-serif;
    font-size: 27px;
    font-weight: 800;
    margin-bottom: 12px;
}

.cta p {
    color: #F5EAF0;
    font-size: 14px;
    line-height: 1.8;
    max-width: 650px;
    margin: auto;
}

/* BUTTONS */

.stButton > button {
    background-color: var(--pink);
    color: #FFFFFF !important;
    border: 1px solid var(--pink);
    border-radius: 9px;
    font-weight: 700;
    min-height: 42px;
    transition: .2s ease;
}

.stButton > button:hover {
    background-color: var(--pink-dark);
    border-color: var(--pink-dark);
    color: #FFFFFF !important;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 28px 10px 5px;
    color: var(--muted);
    font-size: 12px;
    line-height: 1.9;
}

.footer b {
    color: var(--navy);
    letter-spacing: 1.5px;
}

hr {
    border-color: var(--border) !important;
}

/* RESPONSIVE */

@media(max-width: 768px) {

    .hero {
        padding: 38px 25px;
        min-height: auto;
    }

    .hero h1 {
        font-size: 34px;
    }

    .section-heading {
        font-size: 23px;
    }

    .about-card {
        height: auto;
        min-height: auto;
    }

    .content-card,
    .feature-card,
    .user-card {
        min-height: auto;
    }

    .cta h2 {
        font-size: 23px;
    }
}

</style>
""")


# =========================================================
# 5. HERO SECTION
# =========================================================

render_html("""
<div class="hero">

    <div class="hero-label">
        ECONOMIC DATA & ANALYTICS PLATFORM
    </div>

    <h1>Indonesia Economic Landscape</h1>

    <div class="hero-subtitle">
        Explore. Understand. Analyze.
    </div>

    <div class="hero-description">
        Discover Indonesia's economic and market landscape
        through accessible information, interactive
        visualizations, and comparative insights.
        Explore market indicators and gain a deeper
        understanding of financial developments through data.
    </div>

    <div class="hero-tag">
        DATA-DRIVEN PERSPECTIVES ON ECONOMIC DEVELOPMENT
    </div>

</div>
""")

if st.button("Explore Dashboard →", key="hero_explore"):
    navigate_to("Market Overview")

st.write("")
st.divider()


# =========================================================
# 6. ABOUT US
# =========================================================

render_html("""
<div class="section-label">01 — ABOUT US</div>

<div class="section-heading">
    Understanding the Economy Through Data
</div>

<div class="section-description">
    Making economic and market information more accessible,
    structured, and easier to understand.
</div>
""")

col1, col2 = st.columns([1.3, 1], gap="medium")

with col1:

    render_html("""
    <div class="about-card">

        <h3>Our Background</h3>

        <p>
        Economic developments influence various aspects
        of society, from financial markets and investment
        activities to broader economic decision-making.
        Understanding these developments requires access
        to relevant information and the ability to interpret
        data effectively.<br><br>

        However, economic and financial information is often
        distributed across different sources and presented
        in formats that may be difficult to explore.
        This creates a need for a platform that organizes
        information and presents it in a more accessible
        and visual way.
        </p>

    </div>
    """)

with col2:

    render_html("""
    <div class="about-card">

        <h3>Our Purpose</h3>

        <p>
        Indonesia Economic Landscape was developed as
        a platform to explore economic and market
        information through data visualization and
        comparative presentation.<br><br>

        Its purpose is to help users access available
        information, observe market developments, and
        develop a better understanding of financial data
        through an interactive digital environment.
        </p>

    </div>
    """)

st.write("")
st.write("")


# =========================================================
# 7. APPLICATION OVERVIEW
# =========================================================

render_html("""
<div class="section-label">02 — APPLICATION OVERVIEW</div>

<div class="section-heading">
    What Is Indonesia Economic Landscape?
</div>

<div class="section-description">
    A digital platform connecting market information
    with accessible data exploration.
</div>

<div class="content-card">

    <h3>Explore Economic Information in One Platform</h3>

    <p>
    Indonesia Economic Landscape is an interactive platform
    designed to present economic and financial market
    information through structured data, visualizations,
    and comparison features.<br><br>

    The platform provides different ways to explore
    information, including market overviews, graphical
    presentations, and comparisons between available
    data series. These features help users observe
    developments, identify patterns, and interpret
    information more effectively.<br><br>

    By combining data exploration and visualization,
    the application aims to make market information
    more understandable and useful for learning,
    observation, and preliminary analysis.
    </p>

</div>
""")

st.write("")
st.write("")


# =========================================================
# 8. FEATURES & WHAT YOU CAN EXPLORE
# =========================================================

render_html("""
<div class="section-label">
    03 — FEATURES & WHAT YOU CAN EXPLORE
</div>

<div class="section-heading">
    Explore Our Features
</div>

<div class="section-description">
    Discover the available pages and explore economic
    and financial market information from different perspectives.
</div>
""")

features = [
    {
        "icon": "📈",
        "title": "Market Overview",
        "description": (
            "Explore displayed market indicators including "
            "IHSG, S&P 500, Bitcoin, and Ethereum. View market "
            "values, percentage changes, and available trends."
        ),
        "page": "Market Overview"
    },
    {
        "icon": "📊",
        "title": "Data and Charts",
        "description": (
            "Explore available market datasets through graphical "
            "presentations. Observe data movements and patterns "
            "across the periods provided in the application."
        ),
        "page": "Data and Charts"
    },
    {
        "icon": "⚖️",
        "title": "Data Comparison",
        "description": (
            "Explore the comparison page to examine differences "
            "and movements between available data series "
            "and market indicators."
        ),
        "page": "Data Comparison"
    },
    {
        "icon": "👥",
        "title": "Member Profile",
        "description": (
            "Get to know the team behind Indonesia Economic "
            "Landscape and discover the members involved "
            "in developing the platform."
        ),
        "page": "Member Profile"
    }
]

cols = st.columns(2, gap="medium")

for i, feature in enumerate(features):

    with cols[i % 2]:

        render_html(f"""
        <div class="feature-card">

            <div class="feature-icon">
                {feature['icon']}
            </div>

            <h3>{feature['title']}</h3>

            <p>{feature['description']}</p>

        </div>
        """)

        if st.button(
            f"Explore {feature['title']} →",
            key=f"feature_{i}",
            use_container_width=True
        ):
            navigate_to(feature["page"])

st.write("")
st.write("")
st.divider()


# =========================================================
# 9. KEY ADVANTAGES
# =========================================================

render_html("""
<div class="section-label">04 — KEY ADVANTAGES</div>

<div class="section-heading">
    Why Explore This Platform?
</div>

<div class="section-description">
    A practical approach to exploring and understanding
    economic and market information.
</div>
""")

advantages = [
    (
        "Centralized Information",
        "Explore different sections of economic and market information within one digital platform."
    ),
    (
        "Visual Data Presentation",
        "Graphical presentations help users interpret numerical information and observe data movements."
    ),
    (
        "Comparative Perspective",
        "The comparison feature provides another perspective for examining available data series."
    ),
    (
        "Accessible Exploration",
        "A structured interface makes the available information easier to navigate and explore."
    ),
    (
        "Data-Oriented Approach",
        "Encourages users to understand market developments through displayed information and visual evidence."
    )
]

for title, description in advantages:

    render_html(f"""
    <div class="advantage">

        <h4>✓ &nbsp; {title}</h4>

        <p>{description}</p>

    </div>
    """)

st.write("")
st.write("")
st.divider()


# =========================================================
# 10. BENEFITS & TARGET USERS
# =========================================================

render_html("""
<div class="section-label">05 — BENEFITS & TARGET USERS</div>

<div class="section-heading">
    Who Can Benefit From This Platform?
</div>

<div class="section-description">
    Supporting different needs in learning,
    research, and economic observation.
</div>
""")

users = [
    (
        "🎓",
        "Students & Learners",
        "Explore market information, understand financial indicators, and support academic learning activities."
    ),
    (
        "📚",
        "Academics & Researchers",
        "Access displayed information and visualizations as supporting material for preliminary research and analysis."
    ),
    (
        "🌏",
        "General Public",
        "Gain a better understanding of market developments through accessible information and visual presentations."
    ),
    (
        "📈",
        "Economic & Market Observers",
        "Observe available market indicators, examine data movements, and explore comparisons."
    )
]

cols = st.columns(2, gap="medium")

for i, user in enumerate(users):

    with cols[i % 2]:

        render_html(f"""
        <div class="user-card">

            <div class="user-icon">{user[0]}</div>

            <h3>{user[1]}</h3>

            <p>{user[2]}</p>

        </div>
        """)

st.write("")
st.write("")


# =========================================================
# 11. CALL TO ACTION
# =========================================================

render_html("""
<div class="cta">

    <h2>Explore Indonesia Through Data.</h2>

    <p>
        Start exploring available market information,
        discover visual patterns, and gain new perspectives
        through Indonesia Economic Landscape.
    </p>

</div>
""")

st.write("")

if st.button(
    "Start Exploring Now →",
    type="primary",
    use_container_width=True,
    key="bottom_explore"
):
    navigate_to("Market Overview")


# =========================================================
# 12. FOOTER
# =========================================================

render_html("""
<div class="footer">

    <b>INDONESIA ECONOMIC LANDSCAPE</b>

    <br>

    Explore. Understand. Analyze.

    <br>

    An interactive platform for exploring
    economic and financial market information.

    <br><br>

    © 2026 Indonesia Economic Landscape

</div>
""")
