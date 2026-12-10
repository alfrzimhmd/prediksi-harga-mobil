import streamlit as st

def show():
    st.title("Profil Pembuat")
    
    # ==========================================
    # BAGIAN 1: TABEL ANGGOTA KELOMPOK
    # ==========================================
    st.markdown("""
    <h3 style="color: #FFFFFF; font-family: 'Orbitron', sans-serif; margin-bottom: 20px;">
        👥 Anggota Kelompok
    </h3>
    
    <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse; background-color: transparent; color: #E0E0E0; font-family: 'Rajdhani', sans-serif; font-size: 1.05rem;">
            <thead>
                <tr style="border-bottom: 2px solid #333; text-align: left;">
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">↓ Nama Lengkap</th>
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">NIM</th>
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">Peran</th>
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">Email</th>
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">GitHub</th>
                    <th style="padding: 12px; color: #A0A0A0; font-weight: 600;">LinkedIn</th>
                </tr>
            </thead>
            <tbody>
                <!-- Baris 1 -->
                <tr style="border-bottom: 1px solid #222;">
                    <td style="padding: 15px 12px;">Muhtaji Ramadani</td>
                    <td style="padding: 15px 12px;">43050240037</td>
                    <td style="padding: 15px 12px;">Machine Learning Engineer</td>
                    <td style="padding: 15px 12px;"><a href="mailto:email1@example.com" style="color: #4A90E2; text-decoration: none;">Kirim Email</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                </tr>
                <!-- Baris 2 -->
                <tr style="border-bottom: 1px solid #222;">
                    <td style="padding: 15px 12px;">Muhammad Farich</td>
                    <td style="padding: 15px 12px;">43050240055</td>
                    <td style="padding: 15px 12px;">Backend Developer</td>
                    <td style="padding: 15px 12px;"><a href="mailto:email2@example.com" style="color: #4A90E2; text-decoration: none;">Kirim Email</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                </tr>
                <!-- Baris 3 -->
                <tr style="border-bottom: 1px solid #222;">
                    <td style="padding: 15px 12px;">Muhammad Alfarizi</td>
                    <td style="padding: 15px 12px;">43050240050</td>
                    <td style="padding: 15px 12px;">Data Scientist</td>
                    <td style="padding: 15px 12px;"><a href="mailto:email3@example.com" style="color: #4A90E2; text-decoration: none;">Kirim Email</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                </tr>
                <!-- Baris 4 -->
                <tr style="border-bottom: 1px solid #222;">
                    <td style="padding: 15px 12px;">Muftia Ayu Khoirunnisa</td>
                    <td style="padding: 15px 12px;">43050240041</td>
                    <td style="padding: 15px 12px;">UI/UX Designer</td>
                    <td style="padding: 15px 12px;"><a href="mailto:email4@example.com" style="color: #4A90E2; text-decoration: none;">Kirim Email</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                </tr>
                <!-- Baris 5 -->
                <tr style="border-bottom: 1px solid #333;">
                    <td style="padding: 15px 12px;">Lazima Linar Priyagi</td>
                    <td style="padding: 15px 12px;">43050240053</td>
                    <td style="padding: 15px 12px;">Data Analyst</td>
                    <td style="padding: 15px 12px;"><a href="mailto:email5@example.com" style="color: #4A90E2; text-decoration: none;">Kirim Email</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                    <td style="padding: 15px 12px;"><a href="#" target="_blank" style="color: #4A90E2; text-decoration: none;">Kunjungi</a></td>
                </tr>
            </tbody>
        </table>
    </div>
    <br><br>
    """, unsafe_allow_html=True)

    # ==========================================
    # BAGIAN 2: TEKNOLOGI YANG DIGUNAKAN
    # ==========================================
    st.markdown("""
    <h3 style="color: #FFFFFF; font-family: 'Orbitron', sans-serif; margin-bottom: 20px;">
        🛠️ Teknologi yang Digunakan
    </h3>
    """, unsafe_allow_html=True)

    # Kita gunakan kolom agar ikon/teksnya rapi berjajar
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Python</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Bahasa Pemrograman Utama</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Streamlit</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Framework Web App</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Scikit-Learn</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Machine Learning Library</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Pandas & NumPy</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Pengolahan Data</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Plotly</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Visualisasi Interaktif</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Joblib</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Model Serialization</p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">Google Colab</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Environment Training</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        <div class="racing-card" style="text-align: center; padding: 15px;">
            <h4 style="color: #E53935 !important; margin-bottom: 5px;">GitHub</h4>
            <p style="font-size: 0.9rem; color: #A0A0A0;">Version Control</p>
        </div>
        """, unsafe_allow_html=True)