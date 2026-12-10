import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@400;600;700&display=swap');

        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
        #MainMenu { display: none !important; }

        .stApp {
            background-color: #080808;
            background-image: linear-gradient(rgba(8, 8, 8, 0.9), rgba(8, 8, 8, 0.92)),
                url('https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?q=80&w=2000&auto=format&fit=crop');
            background-size: cover;
            background-attachment: fixed;
            color: #E0E0E0;
            font-family: 'Rajdhani', sans-serif;
        }

        [data-testid="stSidebar"] {
            background: rgba(15, 15, 15, 0.9) !important;
            backdrop-filter: blur(10px);
            border-right: 2px solid #E53935;
        }

        h1, h2, h3, h4, h5 {
            font-family: 'Orbitron', sans-serif !important;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: #FFFFFF !important;
        }

        h1 {
            text-shadow: 0 0 15px rgba(229, 57, 53, 0.7);
        }

        p, label, li {
            font-family: 'Rajdhani', sans-serif !important;
            font-size: 1.08rem;
        }

        div[data-baseweb="select"] > div,
        .stNumberInput > div > div > input {
            background-color: #1A1A1A !important;
            border: 1px solid #333333 !important;
            color: #FFFFFF !important;
            border-radius: 6px !important;
            transition: all 0.25s ease;
        }

        div[data-baseweb="select"] > div:hover,
        .stNumberInput > div > div > input:focus {
            border-color: #E53935 !important;
            box-shadow: 0 0 10px rgba(229, 57, 53, 0.45) !important;
        }

        .stButton > button,
        .stFormSubmitButton > button {
            width: 100%;
            background: linear-gradient(90deg, #B71C1C, #E53935);
            color: #FFFFFF;
            border: none;
            border-radius: 6px;
            padding: 14px 28px;
            font-family: 'Orbitron', sans-serif;
            font-weight: 700;
            font-size: 1.05rem;
            letter-spacing: 1.5px;
            transition: all 0.25s ease;
            box-shadow: 0 4px 15px rgba(229, 57, 53, 0.35);
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 22px rgba(229, 57, 53, 0.65);
            background: linear-gradient(90deg, #E53935, #FF5252);
        }

        .racing-card {
            background: rgba(20, 20, 20, 0.84);
            backdrop-filter: blur(6px);
            border: 1px solid #333333;
            border-top: 4px solid #E53935;
            border-radius: 10px;
            padding: 24px;
            margin-bottom: 20px;
            box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
        }

        .section-desc {
            color: #B8B8B8;
            margin-bottom: 14px;
            line-height: 1.6;
        }

        div[data-testid="stMetricValue"] {
            color: #E53935 !important;
            font-family: 'Orbitron', sans-serif !important;
        }

        .result-container {
            background: radial-gradient(circle, #2B0404 0%, #0A0A0A 100%);
            border: 2px solid #E53935;
            border-radius: 14px;
            padding: 36px 24px;
            margin: 20px 0;
            text-align: center;
            box-shadow: 0 0 28px rgba(229, 57, 53, 0.35);
        }

        .price-tag {
            font-family: 'Orbitron', sans-serif;
            font-size: 3.4rem;
            font-weight: 900;
            color: #FFFFFF;
            text-shadow: 0 0 18px rgba(229, 57, 53, 0.85);
            margin: 16px 0;
        }
    </style>
    """, unsafe_allow_html=True)