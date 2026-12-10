import streamlit as st
import pandas as pd
import plotly.express as px

def show():
    st.title("Dokumentasi Machine Learning")
    
    tab1, tab2, tab3 = st.tabs(["📌 Ringkasan", "📊 Perbandingan", "📈 Evaluasi"])
    
    with tab1:
        st.markdown("""
        <div class="racing-card">
            <h3>RANDOM FOREST REGRESSOR</h3>
            <p><b>Jenis:</b> Supervised Learning - Regression</p>
            <p><b>Target:</b> Harga Mobil Bekas (Rp)</p>
            <p><b>Fitur:</b> 17 Fitur (Kategorikal, Numerik, Binary)</p>
            <p><b>Pembagian Data:</b> 80% Training (487 data) | 20% Testing (122 data)</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.info("""
        **Mengapa Random Forest?** 
        Algoritma ini dipilih karena kemampuannya menangkap hubungan **non-linear** antar fitur mobil tanpa mudah mengalami *overfitting*. Random Forest membangun banyak *Decision Tree* dan menggabungkan hasilnya (ensemble) untuk prediksi yang lebih stabil dibandingkan Linear Regression.
        """)
        
    with tab2:
        st.markdown("### Perbandingan Performa Algoritma")
        df_compare = pd.DataFrame({
            "Algoritma": ["Random Forest", "Linear Regression", "Gradient Boosting", "KNN"],
            "MAE (Rp)": [31257090, 35096407, 34523280, 34712295],
            "RMSE (Rp)": [49546726, 52704857, 54176114, 54668743],
            "R² Score": [0.5200, 0.4569, 0.4261, 0.4157]
        })
        st.dataframe(df_compare.style.highlight_max(subset=['R² Score'], color='#E53935')
                                      .highlight_min(subset=['MAE (Rp)', 'RMSE (Rp)'], color='#E53935'), 
                     use_container_width=True)

    with tab3:
        st.markdown("### Visualisasi Hasil Evaluasi")
        col1, col2 = st.columns(2)
        with col1:
            fig_r2 = px.bar(df_compare, x='Algoritma', y='R² Score', title="Perbandingan R² Score", color='Algoritma', color_discrete_sequence=px.colors.sequential.Reds_r)
            fig_r2.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white', font_family="Rajdhani")
            st.plotly_chart(fig_r2, use_container_width=True)
        with col2:
            fig_mae = px.bar(df_compare, x='Algoritma', y='MAE (Rp)', title="Perbandingan MAE", color='Algoritma', color_discrete_sequence=px.colors.sequential.Reds_r)
            fig_mae.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='white', font_family="Rajdhani")
            st.plotly_chart(fig_mae, use_container_width=True)