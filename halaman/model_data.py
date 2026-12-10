import streamlit as st
import pandas as pd
import plotly.express as px


def show():
    st.title("Dokumentasi Machine Learning")
    st.caption(
        "Penjelasan algoritma, pembagian data latih-uji, perbandingan performa antarmodel, serta grafik evaluasi."
    )

    tab1, tab2, tab3 = st.tabs(["Ringkasan", "Perbandingan", "Evaluasi"])

    df_compare = pd.DataFrame({
        "Algoritma": ["Random Forest", "Linear Regression", "Gradient Boosting", "KNN"],
        "MAE (Rp)": [31257090, 35096407, 34523280, 34712295],
        "RMSE (Rp)": [49546726, 52704857, 54176114, 54668743],
        "R² Score": [0.5200, 0.4569, 0.4261, 0.4157],
    })

    with tab1:
        st.markdown(
            """
            <div class="racing-card">
                <h3>RANDOM FOREST REGRESSOR</h3>
                <p><b>Jenis:</b> Supervised Learning - Regression</p>
                <p><b>Target:</b> Harga Mobil Bekas (Rp)</p>
                <p><b>Fitur:</b> 17 Fitur (Kategorikal, Numerik, Binary)</p>
                <p><b>Pembagian Data:</b> 80% Training (487 data) | 20% Testing (122 data)</p>
                <p class="section-desc" style="margin-top: 10px; margin-bottom: 0;">
                    Pembagian 80:20 memisahkan data pelatihan dan pengujian agar performa model dapat diukur pada data yang belum dilihat saat training.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.info(
            "**Mengapa Random Forest?** Algoritma ini dipilih karena mampu menangkap hubungan **non-linear** antar fitur mobil tanpa mudah mengalami *overfitting*. Random Forest menggabungkan prediksi dari banyak *Decision Tree* (ensemble) sehingga hasilnya lebih stabil dibandingkan model regresi tunggal seperti Linear Regression.",
            icon=":material/lightbulb:",
        )

    with tab2:
        st.markdown('<div class="racing-card">', unsafe_allow_html=True)
        st.markdown("### PERBANDINGAN PERFORMA ALGORITMA")
        st.caption(
            "Semakin tinggi nilai R2 (mendekati 1) dan semakin rendah nilai MAE serta RMSE, semakin baik performa model pada data uji."
        )
        st.dataframe(
            df_compare.style.highlight_max(subset=["R² Score"], color="#8E1B1B")
                            .highlight_min(subset=["MAE (Rp)", "RMSE (Rp)"], color="#8E1B1B"),
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="racing-card">', unsafe_allow_html=True)
        st.markdown("### VISUALISASI HASIL EVALUASI")
        st.caption(
            "Grafik berikut membandingkan skor determinasi (R2) dan rata-rata kesalahan absolut (MAE) antaralgoritma."
        )

        col1, col2 = st.columns(2)
        with col1:
            fig_r2 = px.bar(
                df_compare,
                x="Algoritma",
                y="R² Score",
                title="Perbandingan R² Score",
                color="Algoritma",
                color_discrete_sequence=px.colors.sequential.Reds_r,
            )
            fig_r2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                font_family="Rajdhani",
                showlegend=False,
            )
            st.plotly_chart(fig_r2, use_container_width=True)

        with col2:
            fig_mae = px.bar(
                df_compare,
                x="Algoritma",
                y="MAE (Rp)",
                title="Perbandingan MAE (Rp)",
                color="Algoritma",
                color_discrete_sequence=px.colors.sequential.Reds_r,
            )
            fig_mae.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="white",
                font_family="Rajdhani",
                showlegend=False,
            )
            st.plotly_chart(fig_mae, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)