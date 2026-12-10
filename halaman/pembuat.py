import streamlit as st


def show():
    st.title("Profil Pembuat")
    st.caption(
        "Daftar anggota tim pengembang beserta peran masing-masing dan stack teknologi yang digunakan pada proyek."
    )

    st.markdown(
"""<div class="racing-card">
<h3 style="color: #FFFFFF; font-family: 'Orbitron', sans-serif; margin-bottom: 8px;">ANGGOTA KELOMPOK</h3>
<p class="section-desc">Pembagian tugas dan kontak anggota tim pengembang aplikasi prediksi harga mobil bekas.</p>
<div style="overflow-x: auto;">
<table style="width: 100%; border-collapse: collapse; background-color: transparent; color: #E0E0E0; font-family: 'Rajdhani', sans-serif; font-size: 1.05rem;">
<thead>
<tr style="border-bottom: 2px solid #444; text-align: left;">
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">Nama Lengkap</th>
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">NIM</th>
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">Peran</th>
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">Email</th>
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">GitHub</th>
<th style="padding: 12px; color: #B8B8B8; font-weight: 700;">LinkedIn</th>
</tr>
</thead>
<tbody>
<tr style="border-bottom: 1px solid #262626;">
<td style="padding: 14px 12px;">Muhtaji Ramadani</td>
<td style="padding: 14px 12px;">43050240037</td>
<td style="padding: 14px 12px;">Machine Learning Engineer</td>
<td style="padding: 14px 12px;"><a href="mailto:email1@example.com" style="color: #FF6B6B; text-decoration: none;">Kirim Email</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
</tr>
<tr style="border-bottom: 1px solid #262626;">
<td style="padding: 14px 12px;">Muhammad Farich</td>
<td style="padding: 14px 12px;">43050240055</td>
<td style="padding: 14px 12px;">Backend Developer</td>
<td style="padding: 14px 12px;"><a href="mailto:email2@example.com" style="color: #FF6B6B; text-decoration: none;">Kirim Email</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
</tr>
<tr style="border-bottom: 1px solid #262626;">
<td style="padding: 14px 12px;">Muhammad Alfarizi</td>
<td style="padding: 14px 12px;">43050240050</td>
<td style="padding: 14px 12px;">Data Scientist</td>
<td style="padding: 14px 12px;"><a href="mailto:email3@example.com" style="color: #FF6B6B; text-decoration: none;">Kirim Email</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
</tr>
<tr style="border-bottom: 1px solid #262626;">
<td style="padding: 14px 12px;">Muftia Ayu Khoirunnisa</td>
<td style="padding: 14px 12px;">43050240041</td>
<td style="padding: 14px 12px;">UI/UX Designer</td>
<td style="padding: 14px 12px;"><a href="mailto:email4@example.com" style="color: #FF6B6B; text-decoration: none;">Kirim Email</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
</tr>
<tr>
<td style="padding: 14px 12px;">Lazima Linar Priyagi</td>
<td style="padding: 14px 12px;">43050240053</td>
<td style="padding: 14px 12px;">Data Analyst</td>
<td style="padding: 14px 12px;"><a href="mailto:email5@example.com" style="color: #FF6B6B; text-decoration: none;">Kirim Email</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
<td style="padding: 14px 12px;"><a href="#" target="_blank" style="color: #FF6B6B; text-decoration: none;">Kunjungi</a></td>
</tr>
</tbody>
</table>
</div>
</div>""",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <h3 style="color: #FFFFFF; font-family: 'Orbitron', sans-serif; margin-bottom: 8px;">
            TEKNOLOGI YANG DIGUNAKAN
        </h3>
        <p class="section-desc">Perangkat lunak, library, dan layanan yang dipakai untuk pengembangan serta pengelolaan kode proyek.</p>
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Python</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Bahasa Pemrograman Utama</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Streamlit</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Framework Web App</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Scikit-Learn</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Machine Learning Library</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Pandas & NumPy</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Pengolahan Data</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Plotly</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Visualisasi Interaktif</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Joblib</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Model Serialization</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">Google Colab</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Environment Training</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="racing-card" style="text-align: center; padding: 16px;">
                <h4 style="color: #E53935 !important; margin-bottom: 6px;">GitHub</h4>
                <p style="font-size: 0.95rem; color: #B8B8B8; margin-bottom: 0;">Version Control</p>
            </div>
            """,
            unsafe_allow_html=True,
        )