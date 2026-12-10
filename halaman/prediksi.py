import streamlit as st
import pandas as pd
import joblib

PROVINSI_INDONESIA = [
    "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Kepulauan Riau",
    "Jambi", "Sumatera Selatan", "Kepulauan Bangka Belitung", "Bengkulu", "Lampung",
    "DKI Jakarta", "Jawa Barat", "Banten", "Jawa Tengah", "DI Yogyakarta", "Jawa Timur",
    "Bali", "Nusa Tenggara Barat", "Nusa Tenggara Timur",
    "Kalimantan Barat", "Kalimantan Tengah", "Kalimantan Selatan", "Kalimantan Timur", "Kalimantan Utara",
    "Sulawesi Utara", "Gorontalo", "Sulawesi Tengah", "Sulawesi Barat", "Sulawesi Selatan", "Sulawesi Tenggara",
    "Maluku", "Maluku Utara",
    "Papua", "Papua Barat", "Papua Barat Daya", "Papua Tengah", "Papua Pegunungan", "Papua Selatan"
]

# Mapping ke kota yang dikenali oleh model_harga_mobil.joblib
PROVINSI_TO_MODEL_LOC = {
    "DKI Jakarta": "Jakarta Selatan",
    "Jawa Barat": "Bandung",
    "Banten": "Tangerang Selatan",
    "Jawa Timur": "Surabaya",
}


@st.cache_resource
def load_model():
    return joblib.load('model_harga_mobil.joblib')


def format_rupiah(nilai: float) -> str:
    return f"Rp {nilai:,.0f}".replace(",", ".")


def show():
    st.markdown("<h1>KONFIGURATOR MOBIL</h1>", unsafe_allow_html=True)
    st.write("Silakan isi spesifikasi kendaraan di bawah ini:")

    try:
        model = load_model()
    except Exception as e:
        st.error(f"Gagal memuat model. Pastikan file 'model_harga_mobil.joblib' ada di folder utama. Error: {e}")
        return

    with st.form("prediction_form"):
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("#### IDENTITAS")
            brand = st.selectbox("Merek Mobil", [
                "Toyota", "Honda", "Daihatsu", "Mitsubishi", "Suzuki",
                "Nissan", "Wuling", "Mazda", "Datsun", "Hyundai",
                "Chevrolet", "Ford", "BMW"
            ])
            location = st.selectbox("Lokasi Penjual (Provinsi)", PROVINSI_INDONESIA)
            plate_type = st.selectbox("Tipe Plat Nomor", ["even plate", "odd plate"])

        with col2:
            st.markdown("#### SPESIFIKASI")
            year = st.number_input("Tahun Produksi", min_value=1990, max_value=2026, value=2018, step=1)
            transmission = st.selectbox("Transmisi", ["Manual", "Automatic"])
            mileage = st.number_input("Jarak Tempuh (km)", min_value=0, max_value=500000, value=50000, step=1000)

        with col3:
            st.markdown("#### FITUR EKSTRA")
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

        submitted = st.form_submit_button("HITUNG ESTIMASI HARGA")

    if submitted:
        model_location = PROVINSI_TO_MODEL_LOC.get(location, "Jakarta Selatan")

        # Urutan kolom ini SANGAT PENTING dan tidak boleh diubah
        input_data = pd.DataFrame({
            'brand': [brand], 'year': [year], 'mileage (km)': [mileage],
            'location': [model_location], 'transmission': [transmission], 'plate type': [plate_type],
            'rear camera': [1 if rear_camera else 0], 'sun roof': [1 if sun_roof else 0],
            'auto retract mirror': [1 if auto_retract else 0], 'electric parking brake': [1 if electric_brake else 0],
            'map navigator': [1 if map_nav else 0], 'vehicle stability control': [1 if vsc else 0],
            'keyless push start': [1 if keyless else 0], 'sports mode': [1 if sports_mode else 0],
            '360 camera view': [1 if camera_360 else 0], 'power sliding door': [1 if power_door else 0],
            'auto cruise control': [1 if auto_cruise else 0]
        })

        try:
            prediction = model.predict(input_data)[0]
            mae_margin = 31_257_090
            low_est = max(0, prediction - mae_margin)
            high_est = prediction + mae_margin

            st.markdown(f"""
            <div class="result-container">
                <h2 style="color: #E53935 !important; letter-spacing: 5px;">ESTIMASI HARGA PASAR</h2>
                <div class="price-tag">{format_rupiah(prediction)}</div>
                <p style="color: #E0E0E0; font-size: 1.15rem; margin-bottom: 6px;">
                    Rentang wajar (± MAE): <b>{format_rupiah(low_est)} – {format_rupiah(high_est)}</b>
                </p>
                <p style="color: #A0A0A0;">Lokasi: {location} | Model Random Forest (R² = 0.52 | MAE ≈ Rp 31,2 Jt)</p>
            </div>
            """, unsafe_allow_html=True)

            st.warning("**Disclaimer:** Hasil prediksi merupakan estimasi statistik berdasarkan pola data historis, bukan harga jual resmi.")

            display_data = input_data.copy()
            display_data['location'] = location
            with st.expander("LIHAT RINCIAN TELEMETRI DATA"):
                st.dataframe(display_data.T.rename(columns={0: 'Nilai'}), use_container_width=True)

        except Exception as e:
            st.error(f"Terjadi kesalahan saat memprediksi: {e}")