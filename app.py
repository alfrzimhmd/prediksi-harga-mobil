import base64
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Prediksi Harga Mobil Bekas",
    page_icon="🏎️",
    layout="wide"
)


def get_base64_image(image_path: str) -> str | None:
    p = Path(image_path)
    if p.exists() and p.is_file():
        return base64.b64encode(p.read_bytes()).decode("utf-8")
    return None


@st.cache_resource
def load_artifacts():
    model = joblib.load("model_harga_mobil.joblib")
    opsi = joblib.load("opsi_form_web.joblib")
    return model, opsi


try:
    model, opsi = load_artifacts()
except Exception as e:
    st.error(
        f"Gagal memuat artefak model: {e}\n\n"
        "Pastikan 'model_harga_mobil.joblib' dan 'opsi_form_web.joblib' "
        "berada di folder yang sama dengan app.py."
    )
    st.stop()

# Cari gambar latar mobil modifikasi (mendukung bg_mobil.jpg / png / webp)
bg_b64 = None
bg_mime = "image/jpeg"
for candidate, mime in [
    ("bg_mobil.jpg", "image/jpeg"),
]:
    encoded = get_base64_image(candidate)
    if encoded:
        bg_b64 = encoded
        bg_mime = mime
        break

if bg_b64:
    bg_layer_css = f"""
    .stApp {{
        background-image:
            linear-gradient(135deg, rgba(9, 13, 22, 0.88) 0%, rgba(15, 23, 42, 0.78) 55%, rgba(9, 13, 22, 0.90) 100%),
            url("data:{bg_mime};base64,{bg_b64}");
        background-size: cover;
        background-position: center center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }}
    """
else:
    bg_layer_css = """
    .stApp {
        background:
            radial-gradient(circle at 15% 20%, rgba(239, 68, 68, 0.16), transparent 40%),
            radial-gradient(circle at 85% 75%, rgba(56, 189, 248, 0.14), transparent 45%),
            linear-gradient(135deg, #090d16 0%, #0f172a 55%, #090d16 100%);
    }
    """

# Custom CSS: Glassmorphism + Material Symbols Icons + Animasi
st.markdown(
    f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

        html, body, [class*="css"] {{
            font-family: 'Plus Jakarta Sans', sans-serif;
        }}

        {bg_layer_css}

        /* Icon helper — Material Symbols Rounded */
        .msi {{
            font-family: 'Material Symbols Rounded';
            font-weight: normal;
            font-style: normal;
            font-size: 1.25rem;
            line-height: 1;
            letter-spacing: normal;
            text-transform: none;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            white-space: nowrap;
            word-wrap: normal;
            direction: ltr;
            -webkit-font-feature-settings: 'liga';
            -webkit-font-smoothing: antialiased;
            font-variation-settings: 'FILL' 0, 'wght' 500, 'GRAD' 0, 'opsz' 24;
            vertical-align: middle;
        }}

        .msi-filled {{
            font-variation-settings: 'FILL' 1, 'wght' 500, 'GRAD' 0, 'opsz' 24;
        }}

        /* Layout container */
        .block-container {{
            padding-top: 3.2rem;
            padding-bottom: 3rem;
            max-width: 1120px;
        }}

        /* Animations */
        @keyframes floatIcon {{
            0%, 100% {{ transform: translateY(0px) rotate(0deg); }}
            50%      {{ transform: translateY(-3px) rotate(2deg); }}
        }}

        @keyframes fadeSlideUp {{
            from {{ opacity: 0; transform: translateY(14px); }}
            to   {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes pulseGlow {{
            0%, 100% {{ box-shadow: 0 0 18px rgba(239, 68, 68, 0.25); }}
            50%      {{ box-shadow: 0 0 28px rgba(56, 189, 248, 0.35); }}
        }}

        @keyframes shineSweep {{
            0%   {{ background-position: -200% center; }}
            100% {{ background-position: 200% center; }}
        }}

        /* Hero Card */
        .hero-card {{
            background: rgba(15, 23, 42, 0.72);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 22px;
            padding: 26px 30px;
            margin-bottom: 24px;
            animation: fadeSlideUp 0.55s ease-out, pulseGlow 4s infinite ease-in-out;
            transition: transform 0.3s ease, border-color 0.3s ease;
            position: relative;
            overflow: hidden;
        }}

        .hero-card::before {{
            content: "";
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, #ef4444, #38bdf8, transparent);
            background-size: 200% auto;
            animation: shineSweep 4s linear infinite;
        }}

        .hero-card:hover {{
            transform: translateY(-3px);
            border-color: rgba(248, 113, 113, 0.5);
        }}

        .hero-badge {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: rgba(239, 68, 68, 0.16);
            border: 1px solid rgba(248, 113, 113, 0.4);
            color: #fca5a5;
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 0.5px;
            margin-bottom: 12px;
        }}

        .hero-badge .msi {{ font-size: 1rem; }}

        .hero-title-row {{
            display: flex;
            align-items: center;
            gap: 12px;
            margin: 0;
        }}

        .hero-icon-box {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 52px;
            height: 52px;
            border-radius: 14px;
            background: linear-gradient(135deg, rgba(239, 68, 68, 0.25), rgba(56, 189, 248, 0.25));
            border: 1px solid rgba(248, 113, 113, 0.45);
            animation: floatIcon 2.8s ease-in-out infinite;
            flex-shrink: 0;
        }}

        .hero-icon-box .msi {{
            font-size: 2rem;
            color: #ffffff;
        }}

        .hero-title {{
            font-size: 2rem;
            font-weight: 800;
            margin: 0;
            background: linear-gradient(90deg, #ffffff 0%, #bae6fd 55%, #fca5a5 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            line-height: 1.2;
        }}

        .hero-sub {{
            color: #cbd5e1;
            font-size: 0.97rem;
            margin-top: 12px;
            margin-bottom: 0;
            line-height: 1.6;
        }}

        .hero-sub code {{
            background: rgba(56, 189, 248, 0.12);
            color: #7dd3fc;
            padding: 2px 6px;
            border-radius: 6px;
            font-size: 0.86em;
        }}

        header[data-testid="stHeader"] {{
            background: transparent !important;
        }}

        /* Form Container */
        div[data-testid="stForm"] {{
            background: rgba(15, 23, 42, 0.75);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 22px;
            padding: 26px 26px;
            animation: fadeSlideUp 0.65s ease-out;
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }}

        div[data-testid="stForm"]:hover {{
            border-color: rgba(56, 189, 248, 0.45);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
        }}

        /* Section Heading with Icon */
        .section-heading {{
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 1.15rem;
            font-weight: 700;
            color: #e2e8f0;
            margin-bottom: 18px;
        }}

        .section-heading .msi {{
            font-size: 1.5rem;
            color: #38bdf8;
            font-variation-settings: 'FILL' 1, 'wght' 500, 'GRAD' 0, 'opsz' 24;
        }}

        /* Submit Button */
        div[data-testid="stFormSubmitButton"] > button {{
            width: 100%;
            border: none !important;
            border-radius: 14px !important;
            padding: 0.85rem 1.4rem !important;
            font-weight: 700 !important;
            font-size: 1rem !important;
            letter-spacing: 0.3px;
            color: #ffffff !important;
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 45%, #0284c7 100%) !important;
            background-size: 200% 200% !important;
            transition: all 0.3s cubic-bezier(0.22, 1, 0.36, 1) !important;
            box-shadow: 0 8px 20px rgba(239, 68, 68, 0.28) !important;
            display: flex !important;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }}

        div[data-testid="stFormSubmitButton"] > button:hover {{
            transform: translateY(-3px) scale(1.01) !important;
            background-position: right center !important;
            box-shadow: 0 14px 28px rgba(56, 189, 248, 0.38) !important;
        }}

        div[data-testid="stFormSubmitButton"] > button:active {{
            transform: translateY(0px) scale(0.99) !important;
        }}

        /* Result Card */
        .result-card {{
            background: rgba(15, 23, 42, 0.80);
            backdrop-filter: blur(14px);
            -webkit-backdrop-filter: blur(14px);
            border: 1px solid rgba(56, 189, 248, 0.35);
            border-radius: 18px;
            padding: 22px 24px;
            animation: fadeSlideUp 0.45s ease-out;
            transition: transform 0.28s ease, border-color 0.28s ease, box-shadow 0.28s ease;
            position: relative;
            overflow: hidden;
        }}

        .result-card::after {{
            content: "";
            position: absolute;
            inset: 0;
            background: radial-gradient(circle at top right, rgba(56, 189, 248, 0.10), transparent 60%);
            pointer-events: none;
        }}

        .result-card:hover {{
            transform: translateY(-5px);
            border-color: rgba(248, 113, 113, 0.65);
            box-shadow: 0 14px 30px rgba(0, 0, 0, 0.4);
        }}

        .result-icon-box {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: rgba(56, 189, 248, 0.15);
            border: 1px solid rgba(56, 189, 248, 0.35);
        }}

        .result-icon-box .msi {{
            font-size: 1.3rem;
            color: #38bdf8;
            font-variation-settings: 'FILL' 1, 'wght' 600, 'GRAD' 0, 'opsz' 24;
        }}

        .result-icon-box.idr {{
            background: rgba(74, 222, 128, 0.15);
            border-color: rgba(74, 222, 128, 0.4);
        }}

        .result-icon-box.idr .msi {{
            color: #4ade80;
        }}

        .result-label {{
            font-size: 0.82rem;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            color: #94a3b8;
            font-weight: 600;
            margin-top: 14px;
        }}

        .result-value-usd {{
            font-size: 1.9rem;
            font-weight: 800;
            color: #38bdf8;
            margin-top: 4px;
            line-height: 1.15;
        }}

        .result-value-idr {{
            font-size: 1.7rem;
            font-weight: 800;
            color: #4ade80;
            margin-top: 4px;
            line-height: 1.15;
        }}

        /* Footer Box */
        .footer-box {{
            display: flex;
            align-items: flex-start;
            gap: 10px;
            background: rgba(15, 23, 42, 0.65);
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 14px;
            padding: 14px 18px;
            margin-top: 24px;
            color: #94a3b8;
            font-size: 0.85rem;
            line-height: 1.55;
        }}

        .footer-box .msi {{
            font-size: 1.15rem;
            color: #64748b;
            flex-shrink: 0;
            margin-top: 1px;
        }}

        .footer-box code {{
            background: rgba(148, 163, 184, 0.12);
            padding: 1px 6px;
            border-radius: 5px;
            color: #cbd5e1;
            font-size: 0.9em;
        }}

        /* Expander styling */
        div[data-testid="stExpander"] {{
            background: rgba(15, 23, 42, 0.55);
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 12px;
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# Hero Header
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">
            <span class="msi">bolt</span>
            <span>GARAGE ML PREDICTOR • EKONOMI &amp; BISNIS</span>
        </div>
        <div class="hero-title-row">
            <div class="hero-icon-box">
                <span class="msi msi-filled">directions_car</span>
            </div>
            <h1 class="hero-title">Prediksi Harga Mobil Bekas</h1>
        </div>
        <p class="hero-sub">
            Estimasi valuasi mobil bekas secara instan menggunakan model
            <b>Gradient Boosting Regressor</b> dengan transformasi target <code>log1p</code>.
            Atur spesifikasi kendaraan di bawah untuk melihat estimasi harga.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if not bg_b64:
    st.info(
        "💡 Tips aksen latar: letakkan gambar mobil modifikasi bernama **`bg_mobil.jpg`** "
        "(atau `.png` / `.webp`) di folder proyek yang sama dengan `app.py` lalu refresh halaman."
    )

# Form Input
with st.form("form_prediksi_mobil"):
    st.markdown(
        """
        <div class="section-heading">
            <span class="msi">tune</span>
            <span>Spesifikasi Kendaraan</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    col1, col2 = st.columns(2)

    with col1:
        default_brand_idx = opsi["brands"].index("Toyota") if "Toyota" in opsi["brands"] else 0
        brand = st.selectbox("🏁 Merek Mobil (Brand)", opsi["brands"], index=default_brand_idx)

        model_year = st.number_input(
            "📅 Tahun Produksi (Model Year)",
            min_value=1990,
            max_value=2026,
            value=2019,
            step=1
        )

        milage = st.number_input(
            "🛣️ Jarak Tempuh (Miles)",
            min_value=0,
            max_value=500000,
            value=35000,
            step=1000
        )

        horsepower = st.number_input(
            "🔥 Tenaga Mesin (HP)",
            min_value=50.0,
            max_value=1200.0,
            value=220.0,
            step=5.0
        )

    with col2:
        default_fuel_idx = opsi["fuel_types"].index("Gasoline") if "Gasoline" in opsi["fuel_types"] else 0
        fuel_type = st.selectbox("⛽ Jenis Bahan Bakar", opsi["fuel_types"], index=default_fuel_idx)

        default_trans_idx = opsi["transmissions"].index("Automatic") if "Automatic" in opsi["transmissions"] else 0
        transmission = st.selectbox("⚙️ Tipe Transmisi", opsi["transmissions"], index=default_trans_idx)

        default_acc_idx = opsi["accidents"].index("None reported") if "None reported" in opsi["accidents"] else 0
        accident = st.selectbox("🛡️ Riwayat Kecelakaan", opsi["accidents"], index=default_acc_idx)

    st.markdown("")
    submit = st.form_submit_button("Hitung Estimasi Harga Sekarang")

# Proses & Tampilan Hasil
if submit:
    tahun_acuan = opsi.get("tahun_acuan", 2026)
    car_age = max(0, tahun_acuan - int(model_year))

    input_df = pd.DataFrame([{
        "brand": brand,
        "model_year": int(model_year),
        "car_age": int(car_age),
        "milage": float(milage),
        "horsepower": float(horsepower),
        "fuel_type": fuel_type,
        "transmission_clean": transmission,
        "accident": accident
    }])

    pred_log = model.predict(input_df)[0]
    pred_usd = max(0.0, float(np.expm1(pred_log)))
    pred_idr = pred_usd * 16000  # Kurs referensi estimasi

    st.markdown(
        """
        <div class="section-heading" style="margin-top: 24px;">
            <span class="msi">monitoring</span>
            <span>Hasil Estimasi Prediksi</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    r1, r2 = st.columns(2)

    with r1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-icon-box">
                    <span class="msi">payments</span>
                </div>
                <div class="result-label">Estimasi Harga Pasar (USD)</div>
                <div class="result-value-usd">${pred_usd:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with r2:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-icon-box idr">
                    <span class="msi">account_balance</span>
                </div>
                <div class="result-label">Perkiraan Nilai (~Rp16.000/$)</div>
                <div class="result-value-idr">Rp {pred_idr:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("")
    with st.expander("Lihat Detail Fitur yang Diproses Model"):
        st.dataframe(input_df, use_container_width=True)

# Footer Sumber Dataset
st.markdown(
    """
    <div class="footer-box">
        <span class="msi">info</span>
        <div>
            <b>Sumber Dataset Publik:</b> Kaggle — <i>Used Car Price Prediction Dataset</i>
            (<code>taeefnajib/used-car-price-prediction-dataset</code>).
            Hasil prediksi merupakan estimasi berbasis data historis dan bukan patokan harga jual/beli resmi.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)