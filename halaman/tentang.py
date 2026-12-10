import streamlit as st
import pandas as pd


def show():
    st.title("Dokumentasi Dataset")
    st.caption(
        "Ringkasan sumber data, tahapan pembersihan awal, serta kamus kolom yang digunakan untuk melatih model."
    )

    tab_a, tab_b = st.tabs(["Sumber & Ringkasan", "Data Dictionary"])

    with tab_a:
        st.markdown(
            """
            <div class="racing-card">
                <h3>SUMBER DATA</h3>
                <p><b>Dataset:</b> Used Car Listings in Indonesia</p>
                <p><b>Platform:</b> Kaggle</p>
                <p><b>Link:</b> <a href="https://www.kaggle.com/datasets/indraputra21/used-car-listings-in-indonesia" target="_blank" style="color: #E53935;">Buka Dataset di Kaggle</a></p>
                <p class="section-desc" style="margin-top: 10px; margin-bottom: 0;">
                    Dataset memuat catatan listing mobil bekas di Indonesia yang mencakup informasi spesifikasi kendaraan, wilayah penjualan, serta fitur kelengkapan unit.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="racing-card">', unsafe_allow_html=True)
        st.markdown("### RINGKASAN DATASET")
        st.write("- **Total Baris:** 609 data kendaraan bekas")
        st.write("- **Total Kolom Awal:** 28 kolom")
        st.write("- **Missing Values & Duplikat:** 0 (sudah bersih dan siap diproses)")
        st.write("- **Fitur Digunakan:** 17 fitur input setelah menghapus kolom yang tidak relevan seperti `car_name` dan `installment`")
        st.markdown("</div>", unsafe_allow_html=True)

    with tab_b:
        st.markdown('<div class="racing-card">', unsafe_allow_html=True)
        st.markdown("### KAMUS KOLOM UTAMA")
        st.caption(
            "Selain kolom utama di bawah ini, model juga memakai 11 indikator biner (0/1) untuk fitur ekstra kendaraan."
        )
        df_dict = pd.DataFrame({
            "Nama Kolom": [
                "brand",
                "year",
                "mileage (km)",
                "location",
                "transmission",
                "plate type",
                "price (Rp)",
            ],
            "Tipe": [
                "Kategorikal",
                "Numerik",
                "Numerik",
                "Kategorikal",
                "Kategorikal",
                "Kategorikal",
                "Numerik",
            ],
            "Keterangan": [
                "Merek mobil bekas yang ditawarkan",
                "Tahun produksi kendaraan",
                "Total jarak tempuh kendaraan dalam kilometer",
                "Kota atau wilayah lokasi penjual",
                "Jenis transmisi (Manual atau Automatic)",
                "Tipe plat nomor (even plate / odd plate)",
                "Harga jual mobil bekas dalam Rupiah (variabel target)",
            ],
        })
        st.dataframe(df_dict, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)