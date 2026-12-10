import streamlit as st
from ui_shared import apply_custom_css

# 1. Konfigurasi Halaman (WAJIB paling atas)
st.set_page_config(
    page_title="AutoPredict | Harga Mobil Bekas",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Terapkan CSS Racing
apply_custom_css()

# 3. Import Halaman (dari folder halaman)
from halaman import prediksi, model_data, tentang, pembuat

# 4. Sidebar Navigasi Manual
with st.sidebar:
    st.markdown("<h1 style='text-align: center; font-size: 2.5rem; margin-bottom: 0;'>🏎️</h1>", unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center; font-size: 1.5rem; color: #E53935 !important;'>AUTOPREDICT</h2>", unsafe_allow_html=True)
    st.markdown("---")
    
    menu = st.radio("NAVIGASI", [
        "🏠 Beranda", 
        "🏎️ Prediksi Harga", 
        "⚙️ Informasi Model", 
        "📊 Informasi Dataset",
        "👨‍💻 Profil Pembuat"
    ])
    st.markdown("---")
    st.caption("System status: **ONLINE** 🟢")

# 5. Logika Pemanggilan Halaman
if menu == "🏠 Beranda":
    st.markdown("""
    <div style="text-align: center; padding: 60px 20px; margin-bottom: 30px; background: rgba(0,0,0,0.6); border-radius: 15px; border-bottom: 3px solid #E53935;">
        <h1 style="font-size: 4rem; margin-bottom: 10px;">PREDIKSI HARGA MOBIL BEKAS</h1>
        <h3 style="color: #E53935 !important; font-size: 1.5rem; letter-spacing: 3px;">SMART AUTOMOTIVE PRICE PREDICTION</h3>
        <p style="font-size: 1.2rem; max-width: 800px; margin: 20px auto;">Sistem cerdas berbasis Machine Learning untuk mengestimasi harga jual mobil bekas di pasar otomotif Indonesia secara akurat dan instan.</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📈 TELEMETRY DATA")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("TOTAL DATASET", "609 MOBIL")
    col2.metric("AKURASI (R²)", "0.5200")
    col3.metric("ERROR (MAE)", "Rp 31.2 Jt")
    col4.metric("ALGORITMA", "RANDOM FOREST")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="racing-card">
            <h3>⚙️ CARA KERJA SISTEM</h3>
            <ol style="font-size: 1.1rem; line-height: 1.8;">
                <li><b>Input Data:</b> Masukkan spesifikasi mobil Anda di halaman Prediksi.</li>
                <li><b>Processing:</b> Pipeline mengubah data teks menjadi angka.</li>
                <li><b>AI Model:</b> Random Forest memproses pola harga.</li>
                <li><b>Output:</b> Dapatkan estimasi harga secara instan.</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    with col_b:
        st.markdown("""
        <div class="racing-card">
            <h3>🏆 KEUNGGULAN SISTEM</h3>
            <ul style="font-size: 1.1rem; line-height: 1.8;">
                <li>Dilatih dengan data pasar riil Indonesia.</li>
                <li>Menggunakan algoritma Ensemble (Random Forest).</li>
                <li>Akurasi teruji mengungguli Linear Regression.</li>
                <li>Antarmuka modern siap pakai.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif menu == "🏎️ Prediksi Harga":
    prediksi.show()

elif menu == "⚙️ Informasi Model":
    model_data.show()

elif menu == "📊 Informasi Dataset":
    tentang.show()

elif menu == "👨‍💻 Profil Pembuat":
    pembuat.show()