import streamlit as st
import pandas as pd

def show():
    st.title("Dokumentasi Dataset")
    
    tab_a, tab_b = st.tabs(["📁 Sumber & Ringkasan", "📋 Data Dictionary"])
    
    with tab_a:
        st.markdown("""
        <div class="racing-card">
            <h3>SUMBER DATA</h3>
            <p><b>Dataset:</b> Used Car Listings in Indonesia</p>
            <p><b>Platform:</b> Kaggle</p>
            <p><b>Link:</b> <a href="https://www.kaggle.com/datasets/indraputra21/used-car-listings-in-indonesia" target="_blank" style="color: #E53935;">Klik di sini</a></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### Ringkasan")
        st.write("- **Total Baris:** 609 Data")
        st.write("- **Total Kolom Awal:** 28 Kolom")
        st.write("- **Missing Values & Duplikat:** 0 (Dataset Bersih)")
        st.write("- **Fitur Digunakan:** 17 Fitur (Drop `car_name` & `installment`)")
        
    with tab_b:
        df_dict = pd.DataFrame({
            "Nama Kolom": ["brand", "year", "mileage (km)", "location", "transmission", "plate type", "price (Rp)"],
            "Tipe": ["Kategorikal", "Numerik", "Numerik", "Kategorikal", "Kategorikal", "Kategorikal", "Numerik"],
            "Keterangan": ["Merek mobil", "Tahun produksi", "Jarak tempuh", "Kota penjual", "Transmisi", "Plat ganjil/genap", "Harga mobil (Target)"]
        })
        st.dataframe(df_dict, use_container_width=True)