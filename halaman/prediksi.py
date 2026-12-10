import streamlit as st
import pandas as pd
import joblib


@st.cache_resource
def load_model():
    # Pastikan file model_harga_mobil.joblib ada di folder utama
    return joblib.load("model_harga_mobil.joblib")


def show():
    st.markdown("<h1>KONFIGURATOR MOBIL</h1>", unsafe_allow_html=True)
    st.write(
        "Lengkapi data spesifikasi dan fitur kendaraan di bawah ini untuk memperoleh estimasi harga pasar."
    )

    try:
        model = load_model()
    except Exception as e:
        st.error(
            f"Gagal memuat model. Pastikan file 'model_harga_mobil.joblib' tersedia di folder utama. Detail: {e}",
            icon=":material/error:"
        )
        return

    with st.form("prediction_form"):
        st.markdown("<div class='racing-card'>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("#### IDENTITAS & LOKASI")
            st.caption("Informasi merek, wilayah penjualan, dan tipe plat nomor kendaraan.")
            brand = st.selectbox(
                "Merek Mobil",
                [
                    "Toyota", "Honda", "Daihatsu", "Mitsubishi", "Suzuki",
                    "Nissan", "Wuling", "Mazda", "Datsun", "Hyundai",
                    "Chevrolet", "Ford", "BMW"
                ]
            )
            location = st.selectbox(
                "Lokasi Penjual",
                [
                    "Jakarta Utara", "Jakarta Barat", "Jakarta Selatan",
                    "Jakarta Timur", "Jakarta Pusat", "Bogor", "Surabaya",
                    "Tangerang Selatan", "Bekasi", "Bandung", "Malang"
                ]
            )
            plate_type = st.selectbox("Tipe Plat Nomor", ["even plate", "odd plate"])

        with col2:
            st.markdown("#### SPESIFIKASI UTAMA")
            st.caption("Tahun pembuatan, jenis transmisi, dan total jarak tempuh kendaraan.")
            year = st.number_input(
                "Tahun Produksi", min_value=1990, max_value=2024, value=2018, step=1
            )
            transmission = st.selectbox("Transmisi", ["Manual", "Automatic"])
            mileage = st.number_input(
                "Jarak Tempuh (km)", min_value=0, max_value=500000, value=50000, step=1000
            )

        with col3:
            st.markdown("#### FITUR EKSTRA")
            st.caption("Centang fitur keselamatan atau kenyamanan yang tersedia pada unit.")
            rear_camera = st.checkbox("Rear Camera")
            sun_roof = st.checkbox("Sun Roof")
            auto_retract = st.checkbox("Auto Retract Mirror")
            electric_brake = st.checkbox("Electric Parking Brake")
            map_nav = st.checkbox("Map Navigator")
            vsc = st.checkbox("Vehicle Stability Control")
            keyless = st.checkbox("Keyless Push Start")
            sports_mode = st.checkbox("Sports Mode")
            camera_360 = st.checkbox("360 Camera View")
            power_door = st.checkbox("Power Sliding Door")
            auto_cruise = st.checkbox("Auto Cruise Control")

        st.markdown("</div>", unsafe_allow_html=True)
        submitted = st.form_submit_button(
            "HITUNG ESTIMASI HARGA",
            icon=":material/bolt:"
        )

    if submitted:
        # Urutan kolom ini SANGAT PENTING dan tidak boleh diubah
        input_data = pd.DataFrame({
            "brand": [brand],
            "year": [year],
            "mileage (km)": [mileage],
            "location": [location],
            "transmission": [transmission],
            "plate type": [plate_type],
            "rear camera": [1 if rear_camera else 0],
            "sun roof": [1 if sun_roof else 0],
            "auto retract mirror": [1 if auto_retract else 0],
            "electric parking brake": [1 if electric_brake else 0],
            "map navigator": [1 if map_nav else 0],
            "vehicle stability control": [1 if vsc else 0],
            "keyless push start": [1 if keyless else 0],
            "sports mode": [1 if sports_mode else 0],
            "360 camera view": [1 if camera_360 else 0],
            "power sliding door": [1 if power_door else 0],
            "auto cruise control": [1 if auto_cruise else 0]
        })

        try:
            prediction = model.predict(input_data)[0]

            st.markdown(f"""
            <div class="result-container">
                <h2 style="color: #E53935 !important; letter-spacing: 4px;">ESTIMASI HARGA PASAR</h2>
                <div class="price-tag">Rp {prediction:,.0f}</div>
                <p style="color: #B8B8B8; margin-bottom: 0;">
                    Diperkirakan menggunakan model Random Forest (R2 = 0.52) berdasarkan data historis.
                </p>
            </div>
            """, unsafe_allow_html=True)

            st.warning(
                "Disclaimer: Hasil prediksi merupakan estimasi statistik berdasarkan pola data historis, bukan harga jual resmi atau acuan penilaian fisik kendaraan.",
                icon=":material/info:"
            )

            with st.expander("Lihat Rincian Telemetri Data", icon=":material/analytics:"):
                st.dataframe(input_data.T.rename(columns={0: "Nilai"}), use_container_width=True)

        except Exception as e:
            st.error(f"Terjadi kesalahan saat memprediksi: {e}", icon=":material/error:")