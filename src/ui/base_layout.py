
import streamlit as st


def style_background_home():

    st.markdown("""
        <style>
            .stApp {
                background-color: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 3rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown("""
        <style>
            .stApp {
                background-color: #E0E3FF !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():

    st.markdown("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');


        /* =========================
           GENERAL LAYOUT
        ========================= */

        #MainMenu, footer {
            visibility: hidden;
        }

        header {
            visibility: hidden;
        }

        .block-container {
            padding-top: 1.5rem !important;
        }


        /* =========================
           GENERAL TEXT
        ========================= */

        .stApp {
            color: #2F2D2B !important;
            font-family: 'Outfit', sans-serif !important;
        }

        .stApp h1,
        .stApp h2 {
            font-family: 'Climate Crisis', sans-serif !important;
        }

        .stApp h1 {
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0 !important;
        }

        .stApp h2 {
            font-size: 2rem !important;
            line-height: 0.9 !important;
            margin-bottom: 0 !important;
        }

        .stApp h3,
        .stApp h4,
        .stApp p {
            font-family: 'Outfit', sans-serif !important;
            color: #333333 !important;
            -webkit-text-fill-color: #333333 !important;
        }


        /* =========================
           HOME PAGE BRAND
        ========================= */

        .stApp #snapclass-home-brand {
            font-family: 'Climate Crisis', sans-serif !important;
            color: #E0E3FF !important;
            -webkit-text-fill-color: #E0E3FF !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            text-align: center !important;
            margin: 0 !important;
        }


        /* =========================
           DASHBOARD BRAND
        ========================= */

        .stApp #snapclass-dashboard-brand {
            font-family: 'Climate Crisis', sans-serif !important;
            color: #5865F2 !important;
            -webkit-text-fill-color: #5865F2 !important;
            font-size: 2.2rem !important;
            line-height: 0.85 !important;
            margin: 0 !important;
            text-align: left !important;
        }


        /* =========================
           INPUT FIELDS
        ========================= */

        .stApp div[data-testid="stTextInput"] input,
        .stApp div[data-testid="stNumberInput"] input,
        .stApp div[data-testid="stTextArea"] textarea {

            background-color: #FFFFFF !important;
            color: #2F2D2B !important;
            -webkit-text-fill-color: #2F2D2B !important;

            border: 1px solid #A5A9C7 !important;
            border-radius: 0.65rem !important;
        }

        .stApp div[data-testid="stTextInput"] input::placeholder,
        .stApp div[data-testid="stTextArea"] textarea::placeholder {

            color: #777777 !important;
            -webkit-text-fill-color: #777777 !important;
            opacity: 1 !important;
        }


        /* =========================
           WIDGET LABELS
        ========================= */

        .stApp [data-testid="stWidgetLabel"] p,
        .stApp label {
            color: #2F2D2B !important;
            -webkit-text-fill-color: #2F2D2B !important;
            font-family: 'Outfit', sans-serif !important;
        }


        /* =========================
           SELECTBOX
        ========================= */

        .stApp div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: #2F2D2B !important;
        }


        /* =========================
           BUTTONS
        ========================= */

        .stApp div[data-testid="stButton"] button {

            border-radius: 1.5rem !important;
            background-color: #5865F2 !important;
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;

            padding: 10px 20px !important;
            border: none !important;

            transition: transform 0.25s ease-in-out !important;
        }

        /* Button inner text and icons */

        .stApp div[data-testid="stButton"] button p,
        .stApp div[data-testid="stButton"] button span,
        .stApp div[data-testid="stButton"] button svg {
            color: #FFFFFF !important;
            -webkit-text-fill-color: #FFFFFF !important;
        }

        /* Secondary buttons */

        .stApp div[data-testid="stButton"] button[kind="secondary"] {
            background-color: #EB459E !important;
        }

        /* Tertiary buttons */

        .stApp div[data-testid="stButton"] button[kind="tertiary"] {
            background-color: #2F2D2B !important;
        }

        .stApp div[data-testid="stButton"] button:hover {
            transform: scale(1.03);
        }

        /* HOME SNAP CLASS */
        #snapclass-home-brand {
            color: #E0E3FF !important;
            -webkit-text-fill-color: #E0E3FF !important;
        }

        /* DASHBOARD SNAP CLASS */
        #snapclass-dashboard-brand {
            color: #5865F2 !important;
            -webkit-text-fill-color: #5865F2 !important;
        }

        /* DASHBOARD SNAP CLASS BRAND */
        #snapclass-dashboard-brand {
            display: block;
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 2.2rem !important;
            line-height: 0.85 !important;
            color: #5865F2 !important;
            -webkit-text-fill-color: #5865F2 !important;
            margin: 0 !important;
            text-align: left !important;
        }

        </style>
    """, unsafe_allow_html=True)
