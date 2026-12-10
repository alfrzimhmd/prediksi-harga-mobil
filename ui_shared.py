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
            background-image: linear-gradient(rgba(8,8,8, 0.9), rgba(8,8,8, 0.9)), url('https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?q=80&w=2000&auto=format&fit=crop');
            background-size: cover;
            background-attachment: fixed;
            color: #E0E0E0;
            font-family: 'Rajdhani', sans-serif;
        }

        [data-testid="stSidebar"] {
            background: rgba(15, 15, 15, 0.85) !important;
            backdrop-filter: blur(10px);
            border-right: 2px solid #E53935;
        }

        h1, h2, h3, h4, h5 {
            font-family: 'Orbitron', sans-serif !important;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: #FFFFFF !important;
        }
        h1 { text-shadow: 0 0 15px rgba(229, 57, 53, 0.8); }
        
        p, label { font-family: 'Rajdhani', sans-serif !important; font-size: 1.1rem; }

        div[data-baseweb="select"] > div, .stNumberInput > div > div > input {
            background-color: #1A1A1A !important;
            border: 1px solid #333 !important;
            color: #FFF !important;
            border-radius: 5px !important;
            transition: all 0.3s ease;
        }
        div[data-baseweb="select"] > div:hover, .stNumberInput > div > div > input:focus {
            border-color: #E53935 !important;
            box-shadow: 0 0 10px rgba(229, 57, 53, 0.5) !important;
        }

        .stButton>button {
            width: 100%;
            background: linear-gradient(90deg, #B71C1C, #E53935);
            color: white;
            border: none;
            border-radius: 5px;
            padding: 15px 30px;
            font-family: 'Orbitron', sans-serif;
            font-weight: 700;
            font-size: 1.2rem;
            letter-spacing: 2px;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(229, 57, 53, 0.4);
        }
        .stButton>button:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(229, 57, 53, 0.8);
            background: linear-gradient(90deg, #E53935, #FF5252);
        }

        .racing-card {
            background: rgba(20, 20, 20, 0.8);
            backdrop-filter: blur(5px);
            border: 1px solid #333;
            border-top: 4px solid #E53935;
            border-radius: 10px;
            padding: 25px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        .racing-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(229, 57, 53, 0.2);
        }

        div[data-testid="stMetricValue"] {
            color: #E53935 !important;
            font-family: 'Orbitron', sans-serif !important;
        }
        
        .result-container {
            background: radial-gradient(circle, #2D0000 0%, #080808 100%);
            border: 2px solid #E53935;
            border-radius: 15px;
            padding: 40px;
            text-align: center;
            box-shadow: inset 0 0 30px rgba(229, 57, 53, 0.3), 0 0 30px rgba(229, 57, 53, 0.5);
            animation: pulseGlow 2s infinite alternate;
        }
        @keyframes pulseGlow {
            from { box-shadow: inset 0 0 30px rgba(229, 57, 53, 0.3), 0 0 20px rgba(229, 57, 53, 0.3); }
            to { box-shadow: inset 0 0 30px rgba(229, 57, 53, 0.6), 0 0 40px rgba(229, 57, 53, 0.8); }
        }
        .price-tag {
            font-family: 'Orbitron', sans-serif;
            font-size: 4rem;
            font-weight: 900;
            color: #FFFFFF;
            text-shadow: 0 0 20px #E53935;
            margin: 20px 0;
        }
    </style>
    """, unsafe_allow_html=True)