import streamlit as st
import pandas as pd
import plotly.express as px


@st.cache_data
def load_dataset():
    return pd.read_csv("data/used_car.csv")


def show():
    st.title("Dokumentasi Dataset")

    try:
        df = load_dataset()
    except Exception as e:
        st.error(f"Gagal memuat dataset 'data/used_car.csv': {e}")
        df = None

    tab_a, tab_b, tab_c = st.tabs(["📁 Sumber & Ringkasan", "🔍 Eksplorasi Data", "📋 Data Dictionary"])

    with tab_a:
        st.markdown("""
        <div class="racing-card">
            <h3>SUMBER DATA</h3>
            <p><b>Dataset:</b> Used Car Listings in Indonesia</p>
            <p><b>Platform:</b> Kaggle</p>
            <p><b>Link:</b> <a href="https://www.kaggle.com/datasets/indraputra21/used-car-listings-in-indonesia" target="_blank" style="color: #E53935;">Klik di sini</a></p>
        </div>
        """, unsafe_allow_html=True)

        if df is not None:
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Data", f"{len(df):,} Mobil".replace(",", "."))
            col2.metric("Jumlah Merek", f"{df['brand'].nunique()} Merek")
            col3.metric("Rata-rata Harga", f"Rp {df['price (Rp)'].mean() / 1e6:,.1f} Jt".replace(",", "."))

            st.markdown("### Rata-rata Harga per Merek")
            avg_brand = (
                df.groupby("brand", as_index=False)["price (Rp)"]
                .mean()
                .sort_values("price (Rp)", ascending=False)
            )
            fig = px.bar(
                avg_brand,
                x="brand",
                y="price (Rp)",
                title="Rata-rata Harga Mobil Bekas Berdasarkan Merek",
                labels={"brand": "Merek", "price (Rp)": "Rata-rata Harga (Rp)"},
                color="price (Rp)",
                color_continuous_scale="Reds",
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                font_family="Rajdhani",
                showlegend=False,
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.markdown("### Ringkasan")
            st.write("- **Total Baris:** 609 Data")
            st.write("- **Fitur Digunakan:** 17 Fitur")

    with tab_b:
        if df is not None:
            brands = sorted(df["brand"].dropna().unique().tolist())
            selected_brands = st.multiselect("Filter berdasarkan Merek:", brands, default=brands[:3])
            filtered_df = df[df["brand"].isin(selected_brands)] if selected_brands else df
            st.caption(f"Menampilkan {len(filtered_df)} data mobil.")
            st.dataframe(filtered_df, use_container_width=True)
        else:
            st.info("Dataset tidak tersedia untuk ditampilkan.")

    with tab_c:
        df_dict = pd.DataFrame({
            "Nama Kolom": [
                "brand", "year", "mileage (km)", "location", "transmission",
                "plate type", "rear camera .. auto cruise control (11 fitur)", "price (Rp)"
            ],
            "Tipe": [
                "Kategorikal", "Numerik", "Numerik", "Kategorikal", "Kategorikal",
                "Kategorikal", "Binary (0 / 1)", "Numerik (Target)"
            ],
            "Keterangan": [
                "Merek mobil (Toyota, Honda, Daihatsu, dll.)",
                "Tahun produksi kendaraan",
                "Jarak tempuh kendaraan dalam kilometer",
                "Kota penjual di Indonesia",
                "Jenis transmisi (Manual / Automatic)",
                "Tipe plat nomor (even plate / odd plate)",
                "Kelengkapan fitur ekstra kendaraan",
                "Harga jual mobil bekas dalam Rupiah"
            ]
        })
        st.dataframe(df_dict, use_container_width=True)