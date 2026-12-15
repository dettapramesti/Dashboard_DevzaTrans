import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Devza Trans - Dashboard Profitabilitas Armada",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS Full Dark Mode Go Green
st.markdown("""
<style>
.stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
    background-color: #07130e !important;
    color: #ecfdf5 !important;
}
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2.5rem;
    max-width: 1200px;
}
[data-testid="collapsedControl"] {
    display: none;
}
.stApp p, .stApp span, .stApp label, .stApp div,
.stApp h1, .stApp h2, .stApp h3, .stApp h4,
div[data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label p,
div[data-testid="stSelectbox"] label p,
div[data-testid="stNumberInput"] label p,
div[data-testid="stMultiSelect"] label p {
    color: #ecfdf5 !important;
}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #0d2118 !important;
    color: #ecfdf5 !important;
    border-color: #16a34a !important;
}
input {
    color: #ecfdf5 !important;
}
button[kind="secondary"] {
    background-color: #132e22 !important;
    color: #a7f3d0 !important;
    border-color: #16a34a !important;
}
.hero-banner {
    background: linear-gradient(135deg, #042f24 0%, #065f46 55%, #0f5132 100%) !important;
    padding: 1.8rem 2.2rem;
    border-radius: 16px;
    margin-bottom: 1.25rem;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
    border: 1px solid #15803d;
    border-bottom: 5px solid #84cc16;
}
.hero-badge {
    display: inline-block;
    background-color: rgba(16, 185, 129, 0.16);
    border: 1px solid rgba(163, 230, 53, 0.5);
    color: #bef264 !important;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-bottom: 0.7rem;
}
.hero-title {
    font-size: clamp(1.5rem, 3vw, 2.1rem);
    font-weight: 800;
    margin: 0;
    line-height: 1.25;
    color: #ffffff !important;
}
.hero-title span {
    color: #bef264 !important;
}
.hero-tagline {
    font-size: 1rem;
    font-weight: 600;
    color: #d9f99d !important;
    margin-top: 0.4rem;
    margin-bottom: 0.6rem;
}
.hero-desc {
    font-size: 0.92rem;
    color: #d1fae5 !important;
    max-width: 960px;
    line-height: 1.6;
    margin: 0;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 0.75rem;
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    padding: 0.45rem;
    border-radius: 12px;
    margin-bottom: 1.25rem;
}
.stTabs [data-baseweb="tab"] {
    height: 44px;
    border-radius: 8px;
    padding: 0 1.25rem;
    font-weight: 700;
    background-color: transparent !important;
}
.stTabs [data-baseweb="tab"] p {
    color: #86efac !important;
    font-weight: 700 !important;
}
.stTabs [aria-selected="true"] {
    background-color: #16a34a !important;
}
.stTabs [aria-selected="true"] p {
    color: #ffffff !important;
}
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #0d2118 !important;
    border: 1px solid #166534 !important;
    border-left: 5px solid #22c55e !important;
    border-radius: 12px !important;
    padding: 0.75rem 1.1rem !important;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
    margin-bottom: 1.25rem;
}
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.kpi-card {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-top: 4px solid #22c55e;
    border-radius: 12px;
    padding: 1.15rem 1.25rem;
    box-shadow: 0 6px 16px rgba(0, 0, 0, 0.35);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.kpi-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #86efac !important;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 0.4rem;
}
.kpi-value {
    font-size: clamp(1.3rem, 2vw, 1.65rem);
    font-weight: 800;
    color: #ffffff !important;
    line-height: 1.25;
    margin-bottom: 0.5rem;
    overflow-wrap: break-word;
}
.kpi-sub {
    font-size: 0.8rem;
    font-weight: 600;
    color: #bef264 !important;
    background-color: rgba(34, 197, 94, 0.14) !important;
    border: 1px solid rgba(34, 197, 94, 0.3);
    padding: 0.3rem 0.65rem;
    border-radius: 6px;
    width: fit-content;
}
.sim-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 0.9rem;
    margin-top: 0.75rem;
    margin-bottom: 1rem;
}
.sim-card {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-left: 4px solid #22c55e;
    border-radius: 10px;
    padding: 0.95rem 1.1rem;
}
.sim-label {
    font-size: 0.8rem;
    font-weight: 700;
    color: #86efac !important;
    margin-bottom: 0.3rem;
}
.sim-value {
    font-size: 1.25rem;
    font-weight: 800;
    color: #ffffff !important;
}
.insight-box {
    background-color: #0d2118 !important;
    border: 1px solid #14532d;
    border-left: 5px solid #a3e635;
    border-radius: 12px;
    padding: 1.1rem 1.3rem;
    margin-bottom: 1rem;
}
.watermark-floating {
    position: fixed;
    bottom: 16px;
    right: 20px;
    background-color: rgba(13, 33, 24, 0.92);
    color: #bef264 !important;
    padding: 7px 15px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    border: 1px solid #22c55e;
    z-index: 9999;
    pointer-events: none;
}
.footer-kelompok3 {
    margin-top: 1.5rem;
    padding-top: 1rem;
    border-top: 1px solid #14532d;
    text-align: center;
    font-size: 0.85rem;
    color: #86efac !important;
}
</style>

<div class="hero-banner">
    <div class="hero-badge">🚌 Proyek Akhir Dasar-Dasar Pemrograman • Akuntansi Manajerial Polines (AM-3D)</div>
    <h1 class="hero-title">Dashboard Profitabilitas Armada <span>Devza Trans</span></h1>
    <div class="hero-tagline">Periode Maret–September 2026 • Big Bus (50 Kursi) & Medium Bus (33 Kursi)</div>
    <p class="hero-desc">Analisis profitabilitas per unit bus, tipe bus, musim ramai/sepi, serta dampak biaya perawatan berbasis <b>data_transaksi.csv</b> dan <b>buku_kas.csv</b> (Jl. Prof. Soedarto No. 9, Sumurboto, Tembalang, Semarang).</p>
</div>
""", unsafe_allow_html=True)

def rp(x: float) -> str:
    return "Rp" + f"{x:,.0f}".replace(",", ".")

@st.cache_data
def muat_data(file_tr: str = "data_transaksi.csv", file_kas: str = "buku_kas.csv"):
    tr = pd.read_csv(file_tr, sep=";", encoding="utf-8-sig")
    kas = pd.read_csv(file_kas, sep=";", encoding="utf-8-sig")

    tr.columns = tr.columns.str.strip().str.lower()
    kas.columns = kas.columns.str.strip().str.lower()

    for col in ["produk_layanan", "kategori", "kanal", "musim", "tujuan"]:
        tr[col] = tr[col].astype(str).str.strip().str.title()

    kas["bus"] = kas["bus"].astype(str).str.strip().str.title()
    kas["keterangan"] = kas["keterangan"].astype(str).str.strip()
    kas["jenis"] = kas["jenis"].astype(str).str.strip().str.lower()
    kas["kategori_biaya"] = kas["kategori_biaya"].astype(str).str.strip().str.lower()

    for col in ["qty", "harga_satuan", "biaya_satuan", "jumlah_kursi"]:
        tr[col] = pd.to_numeric(tr[col], errors="coerce")
    kas["nilai"] = pd.to_numeric(kas["nilai"], errors="coerce")

    tr["tanggal"] = pd.to_datetime(tr["tanggal"], errors="coerce")
    kas["tanggal"] = pd.to_datetime(kas["tanggal"], errors="coerce")

    tr = tr.drop_duplicates().dropna(subset=["tanggal", "qty", "harga_satuan", "biaya_satuan"]).reset_index(drop=True)
    tr["bulan"] = tr["tanggal"].dt.to_period("M").astype(str)
    tr["pendapatan"] = tr["qty"] * tr["harga_satuan"]
    tr["biaya_total"] = tr["qty"] * tr["biaya_satuan"]
    tr["laba_kotor"] = tr["pendapatan"] - tr["biaya_total"]
    tr["margin_pct"] = np.where(tr["pendapatan"] > 0, tr["laba_kotor"] / tr["pendapatan"] * 100, 0.0)
    tr["laba_per_kursi"] = np.where(tr["jumlah_kursi"] > 0, tr["laba_kotor"] / tr["jumlah_kursi"], 0.0)

    return tr, kas

try:
    tr, kas = muat_data()
except FileNotFoundError as e:
    st.error(f"File tidak ditemukan: {e}. Pastikan `data_transaksi.csv` dan `buku_kas.csv` berada di folder yang sama dengan `app.py`.")
    st.stop()

# Navigasi Tab
tab1, tab2 = st.tabs(["📊 Dashboard Profitabilitas", "📋 Jawaban Manajerial, Validasi & Simulasi"])

# ==============================================================================
# TAB 1: DASHBOARD PROFITABILITAS
# ==============================================================================
with tab1:
    with st.container(border=True):
        c_f1, c_f2, c_f3 = st.columns([1.6, 1.2, 1.2], gap="medium")
        bulan_tersedia = sorted(tr["bulan"].unique().tolist())

        with c_f1:
            periode_mode = st.radio(
                "📅 **Filter Periode:**",
                ["Semua (Mar–Sep)", "Mar–Jun", "Jul–Sep", "Pilih Manual"],
                horizontal=True
            )
        with c_f2:
            tipe_pilih = st.selectbox("🚌 **Tipe Bus:**", ["Semua", "Big Bus", "Medium Bus"])
        with c_f3:
            musim_pilih = st.selectbox("🌤️ **Musim:**", ["Semua", "Ramai", "Sepi"])

        if periode_mode == "Semua (Mar–Sep)":
            bulan_aktif = bulan_tersedia
        elif periode_mode == "Mar–Jun":
            bulan_aktif = [b for b in bulan_tersedia if b <= "2026-06"]
        elif periode_mode == "Jul–Sep":
            bulan_aktif = [b for b in bulan_tersedia if b >= "2026-07"]
        else:
            bulan_aktif = st.multiselect("Pilih Bulan:", options=bulan_tersedia, default=bulan_tersedia)

    df_filt = tr[tr["bulan"].isin(bulan_aktif)].copy()
    if tipe_pilih != "Semua":
        df_filt = df_filt[df_filt["kategori"] == tipe_pilih]
    if musim_pilih != "Semua":
        df_filt = df_filt[df_filt["musim"] == musim_pilih]

    # Biaya perawatan dari buku_kas sesuai filter
    rawat_df = kas[(kas["jenis"] == "keluar") & (kas["kategori_biaya"] == "perawatan")].copy()
    rawat_df["bulan"] = rawat_df["tanggal"].dt.to_period("M").astype(str)
    rawat_df = rawat_df[rawat_df["bulan"].isin(bulan_aktif)]
    if tipe_pilih != "Semua":
        bus_dalam_tipe = tr[tr["kategori"] == tipe_pilih]["produk_layanan"].unique()
        rawat_df = rawat_df[rawat_df["bus"].isin(bus_dalam_tipe)]

    pendapatan_total = float(df_filt["pendapatan"].sum())
    laba_kotor_total = float(df_filt["laba_kotor"].sum())
    margin_total = (laba_kotor_total / pendapatan_total * 100) if pendapatan_total > 0 else 0.0
    perawatan_total = float(rawat_df["nilai"].sum())
    laba_setelah_rawat = laba_kotor_total - perawatan_total
    total_trip = int(len(df_filt))

    st.markdown(
        '<div class="kpi-grid">'
        f'<div class="kpi-card"><div class="kpi-label">Pendapatan Total</div><div class="kpi-value">{rp(pendapatan_total)}</div><div class="kpi-sub">{total_trip} trip tercatat</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Laba Kotor Total</div><div class="kpi-value">{rp(laba_kotor_total)}</div><div class="kpi-sub">Setelah solar, kru & biaya trip</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Margin Laba Kotor</div><div class="kpi-value">{margin_total:.1f}%</div><div class="kpi-sub">Biaya rawat: {rp(perawatan_total)}</div></div>'
        f'<div class="kpi-card"><div class="kpi-label">Laba Setelah Perawatan</div><div class="kpi-value">{rp(laba_setelah_rawat)}</div><div class="kpi-sub">Laba kotor − kas perawatan</div></div>'
        '</div>',
        unsafe_allow_html=True
    )

    # Gaya Grafik Dark Emerald
    bg_chart = "#0d2118"
    hijau_emerald = "#10b981"
    hijau_limau = "#a3e635"
    hijau_toska = "#2dd4bf"
    emas_cerah = "#fbbf24"

    def style_ax(ax, title, xlabel, ylabel):
        ax.set_facecolor(bg_chart)
        ax.set_title(title, pad=12, fontsize=10.5, fontweight="bold", color="#ffffff")
        ax.set_xlabel(xlabel, color="#a7f3d0", fontsize=9)
        ax.set_ylabel(ylabel, color="#a7f3d0", fontsize=9)
        ax.tick_params(colors="#d1fae5", labelsize=8.5)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.spines["left"].set_color("#166534")
        ax.spines["bottom"].set_color("#166534")

    # Grafik 1 & 2
    g1, g2 = st.columns(2, gap="medium")

    with g1:
        per_bus = (
            df_filt.groupby("produk_layanan")
            .agg(trip=("no_transaksi", "count"), pendapatan=("pendapatan", "sum"), laba_kotor=("laba_kotor", "sum"))
            .reset_index()
        )
        per_bus["laba_per_trip"] = np.where(per_bus["trip"] > 0, per_bus["laba_kotor"] / per_bus["trip"], 0.0)
        per_bus["margin_pct"] = np.where(per_bus["pendapatan"] > 0, per_bus["laba_kotor"] / per_bus["pendapatan"] * 100, 0.0)
        per_bus = per_bus.sort_values("laba_per_trip", ascending=True)

        fig1, ax1 = plt.subplots(figsize=(7, 4.2), facecolor=bg_chart)
        bars = ax1.barh(per_bus["produk_layanan"], per_bus["laba_per_trip"] / 1e6, color=hijau_emerald, height=0.55)
        for bar, (_, row) in zip(bars, per_bus.iterrows()):
            w = bar.get_width()
            ax1.text(w + 0.05, bar.get_y() + bar.get_height()/2, f"Rp{w:.2f} jt ({row['margin_pct']:.1f}%)",
                     va="center", fontsize=8.5, color="#ecfdf5", fontweight="bold")
        ax1.set_xlim(0, max((per_bus["laba_per_trip"].max() / 1e6) * 1.45, 1.0) if len(per_bus) else 1.0)
        style_ax(ax1, "1. Laba Kotor per Trip & Margin Tiap Bus", "Laba Kotor per Trip (Juta Rp)", "")
        ax1.grid(axis="x", linestyle="--", alpha=0.25, color="#34d399")
        fig1.tight_layout()
        st.pyplot(fig1, use_container_width=True)

    with g2:
        per_tipe = (
            df_filt.groupby("kategori")
            .agg(laba_per_trip=("laba_kotor", "mean"), laba_per_kursi=("laba_per_kursi", "mean"))
            .reindex(["Big Bus", "Medium Bus"]).dropna()
        )
        fig2, ax2 = plt.subplots(figsize=(7, 4.2), facecolor=bg_chart)
        x = np.arange(len(per_tipe))
        w_b = 0.35
        ax2_r = ax2.twinx()

        b_trip = ax2.bar(x - w_b/2, per_tipe["laba_per_trip"] / 1e6, width=w_b, color=hijau_limau, label="Laba / Trip (Juta Rp)")
        b_kursi = ax2_r.bar(x + w_b/2, per_tipe["laba_per_kursi"] / 1e3, width=w_b, color=hijau_toska, label="Laba / Kursi (Ribu Rp)")

        ax2.set_xticks(x)
        ax2.set_xticklabels(per_tipe.index)
        style_ax(ax2, "2. Laba per Trip & per Kursi: Big vs Medium Bus", "", "Laba / Trip (Juta Rp)")
        ax2_r.set_ylabel("Laba / Kursi (Ribu Rp)", color="#99f6e4", fontsize=9)
        ax2_r.tick_params(colors="#99f6e4", labelsize=8.5)
        ax2_r.spines["top"].set_visible(False)
        ax2_r.spines["right"].set_color("#166534")
        ax2.grid(axis="y", linestyle="--", alpha=0.25, color="#34d399")
        fig2.tight_layout()
        st.pyplot(fig2, use_container_width=True)

    # Grafik 3 & 4
    g3, g4 = st.columns(2, gap="medium")

    with g3:
        bul = df_filt.groupby("bulan").agg(pendapatan=("pendapatan", "sum"), laba_kotor=("laba_kotor", "sum")).reset_index()
        fig3, ax3 = plt.subplots(figsize=(7, 4.2), facecolor=bg_chart)
        ax3.plot(bul["bulan"], bul["pendapatan"] / 1e6, marker="o", linewidth=2.2, color=emas_cerah, label="Pendapatan")
        ax3.plot(bul["bulan"], bul["laba_kotor"] / 1e6, marker="s", linewidth=2.2, color=hijau_limau, label="Laba Kotor")
        # Pita musim ramai dari data transaksi
        ramai_bulan = set(tr[tr["musim"] == "Ramai"]["bulan"].unique())
        for i, b in enumerate(bul["bulan"]):
            if b in ramai_bulan:
                ax3.axvspan(i - 0.35, i + 0.35, color="#10b981", alpha=0.12)
        style_ax(ax3, "3. Pendapatan & Laba per Bulan (Pita = Ada Trip Ramai)", "Bulan", "Juta Rp")
        leg3 = ax3.legend(frameon=False, loc="upper left")
        for t in leg3.get_texts():
            t.set_color("#ecfdf5")
        ax3.grid(True, linestyle="--", alpha=0.25, color="#34d399")
        fig3.tight_layout()
        st.pyplot(fig3, use_container_width=True)

    with g4:
        laba_bus = tr[tr["bulan"].isin(bulan_aktif)].groupby("produk_layanan")["laba_kotor"].sum()
        rawat_bus = rawat_df.groupby("bus")["nilai"].sum()
        df_rawat_cmp = pd.DataFrame({"Laba Kotor": laba_bus, "Setelah Perawatan": laba_bus - rawat_bus}).fillna(0)

        fig4, ax4 = plt.subplots(figsize=(7, 4.2), facecolor=bg_chart)
        x4 = np.arange(len(df_rawat_cmp))
        w4 = 0.36
        ax4.bar(x4 - w4/2, df_rawat_cmp["Laba Kotor"] / 1e6, width=w4, color=hijau_emerald, label="Sebelum Perawatan")
        ax4.bar(x4 + w4/2, df_rawat_cmp["Setelah Perawatan"] / 1e6, width=w4, color=hijau_toska, label="Setelah Perawatan")
        ax4.set_xticks(x4)
        ax4.set_xticklabels(df_rawat_cmp.index, rotation=10)
        style_ax(ax4, "4. Laba Kotor per Bus: Sebelum vs Sesudah Perawatan", "", "Juta Rp")
        leg4 = ax4.legend(frameon=False, loc="upper right")
        for t in leg4.get_texts():
            t.set_color("#ecfdf5")
        ax4.grid(axis="y", linestyle="--", alpha=0.25, color="#34d399")
        fig4.tight_layout()
        st.pyplot(fig4, use_container_width=True)

# ==============================================================================
# TAB 2: JAWABAN MANAJERIAL, VALIDASI & SIMULASI
# ==============================================================================
with tab2:
    st.subheader("🎯 Jawaban Pertanyaan Manajerial (Maret–September 2026)")
    st.markdown("""
    <div class="insight-box">
        <b>1. Bus paling efisien:</b> <b>Bus Bilal</b> mencatat laba kotor per trip tertinggi (<b>Rp2.467.278</b>) dan margin tertinggi (<b>56,1%</b>), diikuti Bus Angling Dharmo (Rp2.223.417; 56,0%) dan Bus Medium (Rp1.494.373; 54,5%).<br>
        <b>2. Big Bus vs Medium Bus:</b> Rata-rata laba per trip Big Bus <b>Rp2.351.000</b> (Rp47.020/kursi) vs Medium Bus <b>Rp1.494.373</b> (Rp45.284/kursi).<br>
        <b>3. Musim Ramai vs Sepi:</b> Rata-rata laba per trip musim ramai (<b>Rp2.021.258</b>; 128 trip) lebih rendah <b>Rp57.167</b> dibanding musim sepi (<b>Rp2.078.425</b>; 106 trip), namun total laba musim ramai tetap lebih besar (Rp258.721.000 vs Rp220.313.000).
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📋 Rekapitulasi Bulanan")
    ring_bul = (
        tr.groupby("bulan")
        .agg(Trip=("no_transaksi", "count"), Pendapatan=("pendapatan", "sum"), Biaya_Trip=("biaya_total", "sum"), Laba_Kotor=("laba_kotor", "sum"))
        .reset_index()
    )
    ring_bul["Margin"] = (ring_bul["Laba_Kotor"] / ring_bul["Pendapatan"] * 100).map("{:.1f}%".format)
    for c in ["Pendapatan", "Biaya_Trip", "Laba_Kotor"]:
        ring_bul[c] = ring_bul[c].map(rp)
    st.dataframe(ring_bul, use_container_width=True, hide_index=True)

    st.divider()
    st.subheader("🧮 Simulasi Tarif & Proyeksi Laba Setelah Perawatan")
    s1, s2, s3 = st.columns(3, gap="medium")
    bus_sim = s1.selectbox("Pilih Unit Bus:", sorted(tr["produk_layanan"].unique()))
    trip_sim = s2.number_input("Target Jumlah Trip:", min_value=1, value=12)
    tarif_sim = s3.number_input("Estimasi Tarif per Trip (Rp):", min_value=500000, step=250000, value=4500000)

    hist_bus = tr[tr["produk_layanan"] == bus_sim]
    rasio_biaya = hist_bus["biaya_total"].sum() / hist_bus["pendapatan"].sum()
    rawat_bus_tot = kas[(kas["jenis"] == "keluar") & (kas["kategori_biaya"] == "perawatan") & (kas["bus"] == bus_sim)]["nilai"].sum()
    rawat_per_trip = rawat_bus_tot / len(hist_bus)

    est_pend = trip_sim * tarif_sim
    est_laba_kotor = est_pend * (1 - rasio_biaya)
    est_laba_bersih = est_laba_kotor - (trip_sim * rawat_per_trip)

    st.markdown(
        '<div class="sim-grid">'
        f'<div class="sim-card"><div class="sim-label">Estimasi Pendapatan</div><div class="sim-value">{rp(est_pend)}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Estimasi Laba Kotor</div><div class="sim-value">{rp(est_laba_kotor)}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Est. Biaya Perawatan</div><div class="sim-value">{rp(trip_sim * rawat_per_trip)}</div></div>'
        f'<div class="sim-card"><div class="sim-label">Est. Laba Setelah Rawat</div><div class="sim-value">{rp(est_laba_bersih)}</div></div>'
        '</div>',
        unsafe_allow_html=True
    )

st.markdown("""
<div class="watermark-floating">🚌 Kelompok 3 • AM-3D</div>
<div class="footer-kelompok3">
    Developed by <b style="color:#bef264;">Kelompok 3 (AM-3D Polines)</b> • Dashboard Profitabilitas Devza Trans
</div>
""", unsafe_allow_html=True)
