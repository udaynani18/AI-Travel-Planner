
import os
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = st.secrets.get(
    "API_URL",
    os.getenv("API_URL", "http://127.0.0.1:8000")
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Main background */
.stApp {
    background: #FFFFFF;
    color: #000000;
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Hide Streamlit branding */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102A43, #176B87, #27A6B8);
    padding: 38px;
    border-radius: 22px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 10px 30px rgba(16, 42, 67, 0.15);
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #E0F2FE;
    font-size: 16px;
    margin-bottom: 0;
}

/* All main text and generated data */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp td,
.stApp th,
.stMarkdown,
.stMarkdown p,
.stMarkdown li {
    color: #000000;
}

/* All headings - dark blue */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4,
.stMarkdown h5 {
    color: #12355B !important;
    font-weight: 700;
}

/* Form section headings */
div[data-testid="stForm"] h3 {
    color: #12355B !important;
    font-size: 23px !important;
    font-weight: 800 !important;
    letter-spacing: 0.3px;
}

div[data-testid="stForm"] hr {
    border-color: #B9E5EE !important;
}

.section-subtitle {
    color: #000000;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Form card */
div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 5px 20px rgba(15, 23, 42, 0.05);
}

/* Labels */
label {
    color: #000000 !important;
    font-weight: 600 !important;
}

/* =========================================================
   INPUT FIELDS - WHITE BACKGROUND AND BLACK ENTERED TEXT
   ========================================================= */

/* Text input, number input and textarea outer backgrounds */
div[data-baseweb="input"],
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"],
div[data-baseweb="textarea"] > div {
    background-color: #FFFFFF !important;
}

/* Text and number input */
div[data-baseweb="input"] input,
.stTextInput input,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border-radius: 10px !important;
}

/* Travel preferences textarea */
div[data-baseweb="textarea"] textarea,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border-radius: 10px !important;
}

/* Input borders */
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

/* Placeholder text */
div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder,
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
    opacity: 1 !important;
}

/* Select boxes and dropdown text */
div[data-baseweb="select"] * {
    color: #000000;
}

/* Buttons */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #176B87, #1597A5);
    color: white;
    border: none;
    border-radius: 11px;
    padding: 12px 20px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #102A43;
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Info cards */
.info-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 12px;
}

.info-card .card-label {
    color: #000000;
    font-size: 13px;
    font-weight: 600;
}

.info-card .card-value {
    color: #000000;
    font-size: 21px;
    font-weight: 800;
    margin-top: 7px;
}

/* Results header */
.result-header {
    background: linear-gradient(110deg, #102A43, #176B87);
    padding: 22px;
    border-radius: 16px;
    color: white;
    margin-top: 25px;
    margin-bottom: 20px;
}

.result-header h2 {
    color: white !important;
    margin: 0;
    font-size: 25px;
}

.result-header p {
    color: #D9F2F7 !important;
    margin-top: 8px;
    margin-bottom: 0;
}

/* Generated AI itinerary and result data */
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stMarkdownContainer"] li,
div[data-testid="stMarkdownContainer"] strong,
div[data-testid="stMarkdownContainer"] em {
    color: #000000;
}

/* Generated itinerary headings */
div[data-testid="stMarkdownContainer"] h1,
div[data-testid="stMarkdownContainer"] h2,
div[data-testid="stMarkdownContainer"] h3,
div[data-testid="stMarkdownContainer"] h4 {
    color: #12355B !important;
}

/* =========================================================
   SIDEBAR - KEEP NAVY BACKGROUND AND MAKE EXPLORE WHITE
   ========================================================= */

section[data-testid="stSidebar"] {
    background-color: #102A43 !important;
}

/* Sidebar headings */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] h4 {
    color: #FFFFFF !important;
}

/* Sidebar Explore content and other sidebar text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] li,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] a,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {
    color: #FFFFFF !important;
}

/* Sidebar buttons */
section[data-testid="stSidebar"] .stButton > button {
    background: #1597A5 !important;
    color: #FFFFFF !important;
}

/* Divider */
hr {
    border-color: #E2E8F0;
}

/* Footer */
.custom-footer {
    text-align: center;
    color: #000000;
    font-size: 13px;
    padding: 25px 0 5px 0;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">
    <h1>✈️ AI Travel Planner</h1>
    <p>
        Discover destinations, explore experiences and create
        personalized travel plans with the power of Artificial Intelligence.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# INTRODUCTION
# =========================================================

st.markdown(
    '<div class="section-title">🌍 Plan Your Next Journey</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Enter your travel details and let AI create a personalized itinerary.'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# TRAVEL FORM
# =========================================================

with st.form("trip_form"):

    st.markdown("### 📍 Travel Information")

    col1, col2 = st.columns(2)

    with col1:
        starting_loc = st.text_input(
            "Starting Location",
            placeholder="e.g. Hyderabad"
        )

        no_of_trip_dys = st.number_input(
            "Trip Duration (Days)",
            min_value=1,
            max_value=30,
            value=3,
            step=1
        )

        budget = st.number_input(
            "Total Group Budget (₹)",
            min_value=1000,
            max_value=10_000_000,
            value=25000,
            step=1000
        )

    with col2:
        destination_loc = st.text_input(
            "Destination",
            placeholder="e.g. Goa"
        )

        no_of_people = st.number_input(
            "Number of Travellers",
            min_value=1,
            max_value=20,
            value=2,
            step=1
        )

        st.markdown(
            """
            <div style="
                background:#E0F2FE;
                padding:12px;
                border-radius:10px;
                color:#075985;
                font-size:13px;
                margin-top:8px;">
                💡 Enter your total group budget, not the
                individual traveller budget.
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown("### 🎯 Travel Preferences")

    specifications = st.text_area(
        "What would you like to experience?",
        placeholder=(
            "Example: Beaches, temples, adventure activities, "
            "family-friendly places, vegetarian food, budget travel..."
        ),
        max_chars=1500,
        height=110
    )

    submitted = st.form_submit_button(
        "✈️ Generate My Travel Plan",
        type="primary",
        use_container_width=True
    )


# =========================================================
# FORM SUBMISSION
# =========================================================

if submitted:

    if not starting_loc.strip() or not destination_loc.strip():

        st.error(
            "Please enter both your starting location and destination."
        )

    else:

        payload = {
            "starting_loc": starting_loc.strip(),
            "destination_loc": destination_loc.strip(),
            "no_of_trip_dys": int(no_of_trip_dys),
            "no_of_people": int(no_of_people),
            "budget": float(budget),
            "specifications": specifications.strip()
        }

        st.markdown("""
        <div class="result-header">
            <h2>🧳 Your Travel Plan</h2>
            <p>AI is preparing your personalized travel experience.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.spinner(
            "🤖 AI is analyzing your destination, budget and preferences..."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/plan_trip",
                    json=payload,
                    timeout=120
                )

                if response.ok:

                    data = response.json()

                    st.success(
                        "🎉 Your personalized travel plan is ready!"
                    )

                    # Trip summary

                    st.markdown("### 📌 Trip Summary")

                    c1, c2, c3, c4 = st.columns(4)

                    with c1:
                        st.markdown(
                            f"""
                            <div class="info-card">
                                <div class="card-label">Starting Point</div>
                                <div class="card-value">
                                    {payload['starting_loc']}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    with c2:
                        st.markdown(
                            f"""
                            <div class="info-card">
                                <div class="card-label">Destination</div>
                                <div class="card-value">
                                    {payload['destination_loc']}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    with c3:
                        st.markdown(
                            f"""
                            <div class="info-card">
                                <div class="card-label">Duration</div>
                                <div class="card-value">
                                    {payload['no_of_trip_dys']} Days
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    with c4:
                        st.markdown(
                            f"""
                            <div class="info-card">
                                <div class="card-label">Group Budget</div>
                                <div class="card-value">
                                    ₹{payload['budget']:,.0f}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    # AI generated result

                    st.markdown("---")

                    st.markdown("### 🗺️ Your Personalized Itinerary")

                    content = data.get(
                        "content",
                        "No travel plan was returned."
                    )

                    st.markdown(content)

                    st.markdown("---")

                    st.info(
                        data.get(
                            "note",
                            "Please verify prices and availability before booking."
                        )
                    )

                    with st.expander("⚙️ Technical Details"):

                        st.write(
                            "AI Model:",
                            data.get("model", "Not provided")
                        )

                        st.write(
                            "API Status:",
                            data.get("status", "Success")
                        )

                        st.json(
                            data.get("trip_details", {})
                        )

                else:

                    try:
                        detail = response.json().get(
                            "detail",
                            response.text
                        )

                    except ValueError:
                        detail = response.text

                    st.error(
                        f"API Error ({response.status_code}): {detail}"
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to the FastAPI backend. "
                    "Please start the backend first."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The request timed out. The AI service may be busy. "
                    "Please try again."
                )

            except requests.exceptions.RequestException as exc:

                st.error(f"Request failed: {exc}")

            except ValueError:

                st.error(
                    "The server returned an invalid response. "
                    "Please check the backend."
                )


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("# ✈️ Travel AI")

    st.caption("Your intelligent travel companion")

    st.markdown("---")

    st.markdown("### 🌍 Explore")

    st.markdown("""
    - 📍 Personalized destinations
    - 🏨 Accommodation suggestions
    - 🚆 Transportation planning
    - 🍽️ Food recommendations
    - 💰 Budget estimation
    - 🗓️ Day-by-day itinerary
    """)

    st.markdown("---")

    st.markdown("### 🔌 Backend Status")

    if st.button(
        "Check API Connection",
        use_container_width=True
    ):

        try:

            health = requests.get(
                f"{API_URL}/health",
                timeout=5
            )

            if health.ok:

                st.success("🟢 Backend Connected")

                st.json(health.json())

            else:

                st.warning(
                    f"Backend returned status {health.status_code}"
                )

        except requests.exceptions.RequestException:

            st.error("🔴 Backend is not reachable.")

    st.markdown("---")

    st.markdown("### ⚙️ Application Details")

    st.caption("Frontend: Streamlit")
    st.caption("Backend: FastAPI")
    st.caption("AI Integration: LangChain + Groq")

    st.markdown("---")

    st.markdown("### 📖 API Documentation")

    st.markdown(
        "[Open FastAPI Swagger Docs](https://ai-travel-planner-api-5od8.onrender.com/docs)"
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="custom-footer">
    ✈️ AI Travel Planner | Powered by Python, Streamlit,
    FastAPI, LangChain and Groq AI
    <br><br>
    Plan Smarter. Travel Better. Explore More.
</div>
""", unsafe_allow_html=True)
