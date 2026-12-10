import streamlit as st
from ui_shared import apply_custom_css
from halaman import prediksi, model_data, tentang, pembuat

# 1. Konfigurasi Halaman (WAJIB paling atas)
st.set_page_config(
    page_title="AutoPredict | Harga Mobil Bekas",
    page_icon=":material/directions_car:",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Terapkan CSS Tema
apply_custom_css()

# 3. Sidebar Navigasi Manual
with st.sidebar:
    st.markdown(
        "<h2 style='text-align: center; font-size: 1.6rem; color: #E53935 !important; margin-bottom: 4px;'>AUTOPREDICT</h2>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align: center; color: #B0B0B0; font-size: 0.95rem; margin-top: 0;'>Estimasi Harga Mobil Bekas</p>",
        unsafe_allow_html=True
    )
    st.markdown("---")

    menu = st.radio(
        "NAVIGASI HALAMAN",
        [
            "Beranda",
            "Prediksi Harga",
            "Informasi Model",
            "Informasi Dataset",
            "Profil Pembuat"
        ],
        help="Pilih halaman untuk melihat ringkasan, melakukan prediksi, atau membaca detail teknis."
    )
    st.markdown("---")
    st.caption("Status Sistem: **ONLINE**")

# 4. Logika Pemanggilan Halaman
if menu == "Beranda":
    st.markdown("""
    <div style="text-align: center; padding: 52px 24px; margin-bottom: 28px; background: rgba(0,0,0,0.65); border-radius: 14px; border-bottom: 3px solid #E53935;">
        <h1 style="font-size: 3.4rem; margin-bottom: 10px;">PREDIKSI HARGA MOBIL BEKAS</h1>
        <h3 style="color: #E53935 !important; font-size: 1.25rem; letter-spacing: 3px;">SMART AUTOMOTIVE PRICE PREDICTION</h3>
        <p style="font-size: 1.15rem; max-width: 820px; margin: 18px auto 0; line-height: 1.7; color: #D8D8D8;">
            Aplikasi berbasis Machine Learning untuk membantu memperkirakan kisaran harga jual mobil bekas berdasarkan merek, tahun produksi, jarak tempuh, lokasi, tipe plat nomor, dan kelengkapan fitur kendaraan.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### RINGKASAN PERFORMA SISTEM")
    st.markdown(
        "<p class='section-desc'>Nilai metrik berikut merangkum data latih serta performa evaluasi model yang digunakan pada aplikasi.</p>",
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("TOTAL DATASET", "609 MOBIL", help="Jumlah data kendaraan bekas yang digunakan dalam dataset.")
    col2.metric("AKURASI (R2)", "0.5200", help="Koefisien determinasi pada pengujian model.")
    col3.metric("ERROR (MAE)", "Rp 31.2 Jt", help="Rata-rata selisih absolut antara harga prediksi dan harga aktual.")
    col4.metric("ALGORITMA", "RANDOM FOREST", help="Model regresi berbasis ensemble decision trees.")

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="racing-card">
            <h3>CARA KERJA SISTEM</h3>
            <p class="section-desc">Alur pemrosesan data dari input pengguna hingga estimasi harga tampil di layar:</p>
            <ol style="font-size: 1.08rem; line-height: 1.85; padding-left: 20px;">
                <li><b>Input Spesifikasi:</b> Isi data kendaraan dan fitur tambahan pada menu Prediksi Harga.</li>
                <li><b>Preprocessing Data:</b> Nilai input disusun sesuai struktur fitur dan diproses melalui pipeline model.</li>
                <li><b>Inferensi Model:</b> Algoritma Random Forest memperkirakan nilai harga berdasarkan pola data historis.</li>
                <li><b>Hasil Estimasi:</b> Perkiraan harga ditampilkan beserta rincian data input sebagai transparansi.</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="racing-card">
            <h3>KEUNGGULAN & CATATAN PENGGUNAAN</h3>
            <p class="section-desc">Hal utama yang perlu diperhatikan saat memanfaatkan hasil estimasi sistem:</p>
            <ul style="font-size: 1.08rem; line-height: 1.85; padding-left: 20px;">
                <li><b>Berbasis Data Historis:</b> Mempelajari pola harga dari kumpulan data mobil bekas yang tersedia.</li>
                <li><b>Model Ensemble:</b> Menggunakan Random Forest yang menggabungkan banyak pohon keputusan.</li>
                <li><b>Antarmuka Terstruktur:</b> Memisahkan halaman prediksi, informasi model, dataset, dan tim pembuat.</li>
                <li><b>Referensi Awal:</b> Cocok untuk perkiraan kasar sebelum survei kondisi fisik maupun negosiasi pasar.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif menu == "Prediksi Harga":
    prediksi.show()

elif menu == "Informasi Model":
    model_data.show()

elif menu == "Informasi Dataset":
    tentang.show()

elif menu == "Profil Pembuat":
    pembuat.show()