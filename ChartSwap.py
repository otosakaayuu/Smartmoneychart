import pandas as pd
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import webbrowser  # <--- TAMBAHAN BARU
import os  # <--- TAMBAHAN BARU


def create_risk_appetite_dashboard():
    """
    Fungsi ini menghitung dan memvisualisasikan Risk Appetite Index
    berdasarkan framework Anda.
    """

    # === 1. SIMULATE DATA ACQUISITION (Pandas & NumPy) ===
    # Di dunia nyata, Anda akan menggunakan API (spt yfinance/coingecko)
    # Di sini, kita buat data simulasi menggunakan Pandas & NumPy.

    dates = pd.date_range(start='2025-09-01', periods=60, freq='D')

    # Buat pergerakan harga acak (simulasi)
    np.random.seed(42)
    price_data = {
        'SPY': 100 + np.random.randn(60).cumsum() * 0.5,
        'BTC': 100 + np.random.randn(60).cumsum() * 1.5,
        'TOTAL3': 100 + np.random.randn(60).cumsum() * 2.0,
        'ZN': 100 - np.random.randn(60).cumsum() * 0.2,  # Inverse correlation simulation
        'DXY': 100 + np.random.randn(60).cumsum() * 0.1  # Inverse correlation simulation
    }

    df = pd.DataFrame(price_data, index=dates)

    # === 2. CALCULATE "SUM" METRICS (Pandas) ===
    # Terapkan framework "Risk Appetite Index" Anda

    # 2a. Hitung performance (daily % change)
    perf_df = df.pct_change().fillna(0)

    # 2b. Definisikan bobot (weights) dari file Anda
    weights = {
        'SPY_w': 0.25,
        'BTC_w': 0.25,
        'TOTAL3_w': 0.20,
        'ZN_w': -0.15,  # Inverse performance
        'DXY_w': -0.15  # Inverse performance
    }

    # 2c. Hitung kontribusi harian dari setiap aset ke index
    df['SPY_contrib'] = perf_df['SPY'] * weights['SPY_w']
    df['BTC_contrib'] = perf_df['BTC'] * weights['BTC_w']
    df['TOTAL3_contrib'] = perf_df['TOTAL3'] * weights['TOTAL3_w']
    df['ZN_contrib'] = perf_df['ZN'] * weights['ZN_w']
    df['DXY_contrib'] = perf_df['DXY'] * weights['DXY_w']

    # 2d. Hitung "Risk Appetite Index" harian (SUM dari semua kontribusi)
    index_components = ['SPY_contrib', 'BTC_contrib', 'TOTAL3_contrib', 'ZN_contrib', 'DXY_contrib']
    df['RiskAppetite_DailyScore'] = df[index_components].sum(axis=1)

    # 2e. Hitung Index (kumulatif) untuk melihat tren
    # Kita mulai dari 100
    df['RiskAppetite_Index'] = 100 * (1 + df['RiskAppetite_DailyScore']).cumprod()

    # === 3. VISUALIZE (Plotly) ===
    # Buat chart profesional, interaktif, dan simpan ke file

    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.05,
        subplot_titles=("Thariq's Risk Appetite Index (Berdasarkan Framework Anda)", "Kontribusi Aset Harian")
    )

    # Chart 1: Garis Index (Line Chart)
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['RiskAppetite_Index'],
        name="Risk Appetite Index",
        line=dict(color='blue', width=2)
    ), row=1, col=1)

    # Chart 2: Kontribusi Aset (Stacked Bar Chart)
    colors = {'SPY': 'green', 'BTC': 'orange', 'TOTAL3': 'purple', 'ZN': 'red', 'DXY': 'gray'}

    for asset in ['SPY', 'BTC', 'TOTAL3', 'ZN', 'DXY']:
        fig.add_trace(go.Bar(
            x=df.index,
            y=df[f'{asset}_contrib'],
            name=f'{asset} Contrib.',
            marker_color=colors[asset]
        ), row=2, col=1)

    fig.update_layout(
        barmode='relative',  # Stacked bar
        title_text="Laporan 'Smart Money' Dashboard (Implementasi Plotly)",
        xaxis_title="Tanggal",
        yaxis_title="Nilai Index",
        yaxis2_title="Kontribusi Harian",
        height=800,
        legend_title="Metrics"
    )

    # === 4. PUBLISH (Simpan ke File) ===
    output_file = "risk_appetite_index_dashboard.html"
    fig.write_html(output_file)

    print(f"Dashboard berhasil dibuat! Buka file ini di browser Anda: {output_file}")

    # === 5. OTOMATIS BUKA DI BROWSER (PERBAIKAN) ===
    try:
        # Dapatkan path lengkap file (best practice)
        file_path = os.path.abspath(output_file)
        print(f"Mencoba membuka {file_path} di browser...")

        # Buka file di tab browser baru
        webbrowser.open_new_tab(f'file://{file_path}')
    except Exception as e:
        print(f"Gagal membuka browser secara otomatis. Error: {e}")
        print(f"Silakan buka file secara manual: {file_path}")


# Jalankan fungsi utama
if __name__ == "__main__":
    create_risk_appetite_dashboard()
