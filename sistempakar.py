import streamlit as st
import time

# ─────────────────────────────────────────────────────────────
#  KONFIGURASI HALAMAN
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Sistem Pakar Bencana Alam",
    page_icon="🚨",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ================= CSS (FULL FIX + RESPONSIVE GRID) =================
st.markdown("""
<style>
/* ============================================
   CSS FULL FIX - SISTEM PAKAR BENCANA ALAM
   VERSI CLEAN & PROFESIONAL + RESPONSIVE GRID
   ============================================ */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

* {
    font-family: 'Inter', sans-serif;
    box-sizing: border-box;
}

/* HIDE DEFAULT STREAMLIT */
#MainMenu, footer, header, .stDeployButton {
    visibility: hidden !important;
    display: none !important;
}

/* META VIEWPORT UNTUK RESPONSIVE */
meta {
    viewport: width=device-width, initial-scale=1.0;
}

/* BACKGROUND - CLEAN WHITE */
.stApp {
    background: #F1F5F9;
}

.block-container {
    padding: 2rem 3rem !important;
    max-width: 1200px !important;
    margin: 0 auto;
    background: transparent;
}

/* ========== HEADER ========== */
.header-wrap {
    background: linear-gradient(135deg, #1E3A5F, #2C5F8A);
    border-radius: 24px;
    padding: 32px 28px;
    text-align: center;
    margin-bottom: 32px;
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
}
.header-wrap h1 {
    font-size: 28px;
    font-weight: 700;
    color: white;
    margin: 0;
    letter-spacing: -0.3px;
}
.header-wrap p {
    font-size: 14px;
    color: rgba(255, 255, 255, 0.85);
    margin-top: 8px;
}

/* ========== SECTION TITLE ========== */
.section-title {
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #2C5F8A;
    margin-bottom: 16px;
}

/* ========== GEJALA COUNTER ========== */
.gejala-counter {
    background: white;
    border-radius: 40px;
    padding: 8px 20px;
    font-size: 13px;
    font-weight: 600;
    display: inline-block;
    color: #1E3A5F;
    margin-bottom: 20px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    border: 1px solid #E2E8F0;
}

/* ========== MULTISELECT ========== */
.stMultiSelect [data-baseweb="select"] {
    background: white !important;
    border-radius: 16px !important;
    border: 1px solid #E2E8F0 !important;
}
.stMultiSelect [data-baseweb="select"]:hover {
    border-color: #2C5F8A !important;
}
.stMultiSelect [data-baseweb="tag"] {
    background: #EFF3F6 !important;
    border-radius: 20px !important;
    color: #1E3A5F !important;
}

/* ========== BUTTON ========== */
div.stButton > button {
    background: #C0392B;
    color: white;
    font-weight: 600;
    font-size: 14px;
    border-radius: 40px;
    padding: 12px 28px;
    border: none;
    width: 100%;
    transition: all 0.2s ease;
    cursor: pointer;
    box-shadow: 0 2px 8px rgba(192, 57, 43, 0.2);
}
div.stButton > button:hover {
    background: #A93226;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(192, 57, 43, 0.3);
}
div.stButton > button:active {
    transform: translateY(0);
}

/* ========== CARD HASIL ========== */
.card-tinggi {
    background: white;
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 20px;
    border-left: 5px solid #DC2626;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    transition: all 0.2s ease;
}
.card-tinggi:hover {
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
    transform: translateY(-2px);
}

.card-sedang {
    background: white;
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 20px;
    border-left: 5px solid #F59E0B;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    transition: all 0.2s ease;
}
.card-sedang:hover {
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
    transform: translateY(-2px);
}

.card-rendah {
    background: white;
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 20px;
    border-left: 5px solid #10B981;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    transition: all 0.2s ease;
}
.card-rendah:hover {
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.08);
    transform: translateY(-2px);
}

/* ========== BADGE RISIKO ========== */
.badge-tinggi {
    background: #FEF2F2;
    color: #DC2626;
    padding: 5px 14px;
    border-radius: 40px;
    font-size: 12px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}
.badge-sedang {
    background: #FFFBEB;
    color: #F59E0B;
    padding: 5px 14px;
    border-radius: 40px;
    font-size: 12px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}
.badge-rendah {
    background: #ECFDF5;
    color: #10B981;
    padding: 5px 14px;
    border-radius: 40px;
    font-size: 12px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}

/* ========== JUDUL BENCANA ========== */
.bencana-title {
    font-size: 26px;
    font-weight: 800;
    color: #1E3A5F;
    margin: 12px 0 8px 0;
    letter-spacing: -0.3px;
}

/* ========== DETAIL LABEL ========== */
.detail-label {
    font-size: 11px;
    font-weight: 700;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 16px 0 10px 0;
}

/* ========== GEJALA TAG ========== */
.gejala-tag {
    background: #EFF3F6;
    color: #1E3A5F;
    padding: 5px 14px;
    border-radius: 24px;
    font-size: 12px;
    font-weight: 500;
    display: inline-block;
    margin: 3px 6px 3px 0;
    transition: all 0.2s ease;
}
.gejala-tag:hover {
    background: #E2E8F0;
    transform: scale(1.02);
}

/* ========== REKOMENDASI BOX ========== */
.rekom-box {
    background: #F8FAFC;
    border-radius: 18px;
    padding: 20px;
    margin-top: 20px;
    border-left: 4px solid #C0392B;
}
.rekom-title {
    font-size: 13px;
    font-weight: 800;
    color: #C0392B;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 14px;
}
.rekom-item {
    font-size: 13px;
    color: #334155;
    padding: 8px 0;
    border-bottom: 1px solid #E2E8F0;
    display: flex;
    align-items: center;
    gap: 10px;
}
.rekom-item:before {
    content: "⚠️";
    font-size: 12px;
}
.rekom-item:last-child {
    border-bottom: none;
}

/* ========== NOMOR DARURAT - RESPONSIVE CSS GRID ========== */
.darurat-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    margin-top: 20px;
}
.darurat-card {
    background: white;
    border-radius: 18px;
    padding: 14px 10px;
    text-align: center;
    border: 1px solid #E2E8F0;
    transition: all 0.2s ease;
    cursor: pointer;
}
.darurat-card:hover {
    border-color: #C0392B;
    transform: translateY(-3px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}
.darurat-icon {
    font-size: 26px;
}
.darurat-label {
    font-size: 10px;
    font-weight: 600;
    color: #64748B;
    margin-top: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
.darurat-num {
    font-size: 18px;
    font-weight: 800;
    color: #C0392B;
    margin-top: 4px;
}

/* ========== DIVIDER ========== */
.custom-divider {
    margin: 24px 0;
    border: none;
    border-top: 2px solid #E2E8F0;
}

/* ========== FOOTER ========== */
.footer {
    text-align: center;
    font-size: 11px;
    color: #94A3B8;
    padding: 24px 0 12px;
    border-top: 1px solid #E2E8F0;
    margin-top: 16px;
}

/* ========== WARNING & INFO ========== */
.stAlert {
    border-radius: 16px !important;
    border-left: 4px solid #C0392B !important;
}
.stInfo {
    border-radius: 16px !important;
}

/* ========== RESPONSIVE ========== */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1.2rem !important;
    }
    .header-wrap {
        padding: 24px 20px;
    }
    .header-wrap h1 {
        font-size: 22px;
    }
    .bencana-title {
        font-size: 22px;
    }
    .card-tinggi, .card-sedang, .card-rendah {
        padding: 18px;
    }
    .rekom-item {
        font-size: 12px;
    }
    /* Nomor darurat jadi 2 kolom di HP */
    .darurat-grid {
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
    }
}

@media (max-width: 480px) {
    .block-container {
        padding: 0.8rem !important;
    }
    .header-wrap h1 {
        font-size: 18px;
    }
    .bencana-title {
        font-size: 18px;
    }
    .darurat-grid {
        gap: 10px;
    }
    .darurat-card {
        padding: 10px 8px;
    }
    .darurat-icon {
        font-size: 22px;
    }
    .darurat-num {
        font-size: 16px;
    }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
#  BASIS PENGETAHUAN
# ─────────────────────────────────────────────────────────────
BASIS_PENGETAHUAN = {
    "Banjir": {
        "emoji": "🌊",
        "gejala_utama": ["Hujan deras", "Air naik", "Pemukiman dekat sungai"],
        "gejala_pendukung": ["Angin kencang"],
        "tindakan": [
            "🏃 Segera evakuasi ke tempat yang lebih tinggi",
            "📦 Amankan dokumen penting dan barang berharga",
            "⚡ Matikan aliran listrik sebelum meninggalkan rumah",
            "📞 Hubungi BPBD setempat di nomor 117",
            "🚫 Hindari berjalan di air yang mengalir deras",
            "📻 Ikuti informasi dari radio/media resmi pemerintah",
        ],
    },
    "Gempa Bumi": {
        "emoji": "🌍",
        "gejala_utama": ["Tanah bergetar", "Benda jatuh", "Suara gemuruh"],
        "gejala_pendukung": ["Retakan tanah"],
        "tindakan": [
            "🪑 Drop, Cover, Hold On — berlindung di bawah meja kuat",
            "🚪 Jauhi jendela, kaca, dan benda yang bisa jatuh",
            "🏃 Setelah guncangan berhenti, keluar dengan tertib",
            "🌊 Waspada tsunami jika dekat pantai, segera ke dataran tinggi",
            "📞 Hubungi BPBD: 117 atau Basarnas: 115",
            "🔥 Periksa kebocoran gas sebelum menyalakan api",
        ],
    },
    "Kebakaran Hutan": {
        "emoji": "🔥",
        "gejala_utama": ["Asap tebal", "Terlihat api", "Angin kencang"],
        "gejala_pendukung": ["Pohon tumbang"],
        "tindakan": [
            "😷 Gunakan masker atau kain basah untuk menutup hidung",
            "🏃 Evakuasi searah angin, jangan melawan arah api",
            "💧 Basahi pakaian dan tubuh jika terjebak asap tebal",
            "📞 Hubungi Manggala Agni / BNPB: 021-29827793",
            "🚗 Gunakan kendaraan ber-AC, tutup semua ventilasi",
            "🏠 Tutup semua pintu dan jendela jika terpaksa bertahan",
        ],
    },
    "Tanah Longsor": {
        "emoji": "⛰️",
        "gejala_utama": ["Lereng curam", "Retakan tanah", "Hujan deras"],
        "gejala_pendukung": ["Suara gemuruh", "Pohon tumbang"],
        "tindakan": [
            "🏃 Segera evakuasi menjauhi lereng dan tebing",
            "🚫 Hindari lembah, bantaran sungai, dan daerah rendah",
            "👀 Perhatikan tanda: retakan baru, pohon miring, air keruh",
            "📞 Hubungi BPBD setempat di nomor 117",
            "🏠 Jangan kembali sebelum dinyatakan aman oleh petugas",
            "📻 Pantau informasi cuaca dan peringatan dini BMKG",
        ],
    },
    "Angin Puting Beliung": {
        "emoji": "🌪️",
        "gejala_utama": ["Angin sangat kencang", "Atap berterbangan", "Pohon tumbang"],
        "gejala_pendukung": ["Suara gemuruh", "Hujan deras"],
        "tindakan": [
            "🏠 Masuk ke bangunan kokoh, jauhi jendela dan kaca",
            "🛗 Turun ke lantai paling bawah atau ruang bawah tanah",
            "🚗 Jangan berlindung di kendaraan atau bangunan sementara",
            "🛏️ Lindungi kepala dengan kasur atau bantal tebal",
            "⚡ Matikan listrik dan semua peralatan elektronik",
            "📞 Hubungi BPBD: 117 setelah angin mereda",
        ],
    },
}

SEMUA_GEJALA = [
    "Hujan deras", "Air naik", "Pemukiman dekat sungai",
    "Tanah bergetar", "Benda jatuh", "Suara gemuruh",
    "Asap tebal", "Terlihat api", "Angin kencang",
    "Lereng curam", "Retakan tanah",
    "Angin sangat kencang", "Atap berterbangan", "Pohon tumbang",
]

# ─────────────────────────────────────────────────────────────
#  FUNGSI INFERENSI
# ─────────────────────────────────────────────────────────────
def inferensi(gejala_dipilih):
    hasil = []
    for bencana, data in BASIS_PENGETAHUAN.items():
        cocok_utama = [g for g in data["gejala_utama"] if g in gejala_dipilih]
        cocok_pendukung = [g for g in data["gejala_pendukung"] if g in gejala_dipilih]
        total_cocok = len(cocok_utama) + len(cocok_pendukung)
        
        if total_cocok == 0:
            continue
        
        if len(cocok_utama) >= 2:
            risiko = "Tinggi"
        elif len(cocok_utama) >= 1:
            risiko = "Sedang"
        else:
            risiko = "Rendah"
        
        hasil.append({
            "bencana": bencana,
            "emoji": data["emoji"],
            "risiko": risiko,
            "cocok_utama": cocok_utama,
            "cocok_pendukung": cocok_pendukung,
            "total_cocok": total_cocok,
            "tindakan": data["tindakan"],
        })
    
    hasil.sort(key=lambda x: (len(x["cocok_utama"]), x["total_cocok"]), reverse=True)
    return hasil

# ─────────────────────────────────────────────────────────────
#  FUNGSI RENDER CARD
# ─────────────────────────────────────────────────────────────
def render_card(item):
    risiko = item["risiko"]
    card_class = f"card-{risiko.lower()}"
    badge_class = f"badge-{risiko.lower()}"
    risiko_icon = {"Tinggi": "🔴", "Sedang": "🟡", "Rendah": "🟢"}[risiko]

    if risiko == "Tinggi":
        progress_value = 100
        progress_color = "#DC2626"
        progress_text = "⚠️ KRITIS - Segera Bertindak!"
    elif risiko == "Sedang":
        progress_value = 60
        progress_color = "#F59E0B"
        progress_text = "🟡 WASPADA - Siapkan diri"
    else:
        progress_value = 30
        progress_color = "#10B981"
        progress_text = "🟢 PANTAU - Tetap waspada"

    total_gejala_utama = len(item["cocok_utama"])
    max_gejala_utama = len(BASIS_PENGETAHUAN[item["bencana"]]["gejala_utama"])
    confidence = int((total_gejala_utama / max_gejala_utama) * 100) if max_gejala_utama > 0 else 0

    if total_gejala_utama >= 2:
        gejala_str = ", ".join(item["cocok_utama"])
        alasan = f"✅ Sistem mendeteksi {total_gejala_utama} dari {max_gejala_utama} gejala utama ({gejala_str}). Pola ini sangat sesuai dengan karakteristik {item['bencana']}."
    elif total_gejala_utama == 1:
        gejala_str = item["cocok_utama"][0]
        alasan = f"⚠️ Sistem mendeteksi 1 gejala utama ({gejala_str}) dan {len(item['cocok_pendukung'])} gejala pendukung. Kemungkinan besar mengarah ke {item['bencana']}, namun perlu konfirmasi lebih lanjut."
    else:
        alasan = f"🔍 Sistem hanya mendeteksi gejala pendukung. Hasil ini bersifat peringatan dini terhadap potensi {item['bencana']}. Tetap waspada dan pantau perkembangan."

    st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)

    st.markdown(
        f'<div class="bencana-title">{item["emoji"]} {item["bencana"]}</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1, 2])
    with col1:
        st.markdown(
            f'<span class="{badge_class}">{risiko_icon} Risiko {risiko}</span>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f"""
            <div style="background: #E2E8F0; border-radius: 20px; height: 8px; overflow: hidden;">
                <div style="background: {progress_color}; width: {progress_value}%; height: 8px; border-radius: 20px;"></div>
            </div>
            <div style="font-size: 10px; color: {progress_color}; text-align: right; margin-top: 2px;">
                {progress_text}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        f"""
        <div style="background: #EFF3F6; border-radius: 12px; padding: 12px 14px; margin: 5px 0 15px 0; font-size: 12px; color: #1E3A5F; border-left: 3px solid {progress_color};">
            <strong>🧠 Analisis Sistem:</strong> {alasan}
            <div style="margin-top: 8px;">
                <strong>🎯 Tingkat Keyakinan:</strong> {confidence}% 
                <div style="background: #E2E8F0; border-radius: 10px; height: 4px; width: 100%; margin-top: 4px;">
                    <div style="background: {progress_color}; width: {confidence}%; height: 4px; border-radius: 10px;"></div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="detail-label">✅ Gejala Utama Cocok</div>', unsafe_allow_html=True)
    if item["cocok_utama"]:
        for g in item["cocok_utama"]:
            st.markdown(f'<span class="gejala-tag">{g}</span>', unsafe_allow_html=True)
    else:
        st.markdown("<em>Tidak ada gejala utama yang cocok</em>", unsafe_allow_html=True)

    st.markdown('<div class="detail-label" style="margin-top: 8px;">🔸 Gejala Pendukung</div>', unsafe_allow_html=True)
    if item["cocok_pendukung"]:
        for g in item["cocok_pendukung"]:
            st.markdown(f'<span class="gejala-tag">{g}</span>', unsafe_allow_html=True)
    else:
        st.markdown("<em>Tidak ada</em>", unsafe_allow_html=True)

    rekom_html = '<div class="rekom-box"><div class="rekom-title">🆘 Rekomendasi Tindakan Darurat</div>'
    for t in item["tindakan"]:
        rekom_html += f'<div class="rekom-item">{t}</div>'
    rekom_html += "</div>"
    st.markdown(rekom_html, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-wrap">
    <h1>🚨 Sistem Pakar Bencana Alam</h1>
    <p>Identifikasi Jenis Bencana &amp; Rekomendasi Tindakan Darurat Berbasis Logika If-Then</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
#  INPUT
# ─────────────────────────────────────────────────────────────
st.markdown('<div class="section-title">📋 Pilih Gejala yang Diamati</div>', unsafe_allow_html=True)

gejala_dipilih = st.multiselect(
    label="Pilih semua gejala yang sedang terjadi di sekitar Anda:",
    options=SEMUA_GEJALA,
    placeholder="Ketik atau klik untuk memilih gejala...",
)

jumlah = len(gejala_dipilih)
counter_color = "#4F46E5" if jumlah > 0 else "#94a3b8"
counter_text = f"✅ {jumlah} gejala dipilih" if jumlah > 0 else "Belum ada gejala yang dipilih"
st.markdown(
    f'<div class="gejala-counter" style="color:{counter_color}">{counter_text}</div>',
    unsafe_allow_html=True,
)

st.markdown("<br>", unsafe_allow_html=True)
tombol = st.button("🔍 Identifikasi Bencana")

# ─────────────────────────────────────────────────────────────
#  OUTPUT
# ─────────────────────────────────────────────────────────────
if tombol:
    if not gejala_dipilih:
        st.warning("⚠️ Silakan pilih minimal satu gejala terlebih dahulu.")
    else:
        with st.spinner("Menganalisis gejala yang dipilih..."):
            time.sleep(1.2)

        hasil = inferensi(gejala_dipilih)
        st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
        st.markdown('<div class="section-title">🔎 Hasil Identifikasi</div>', unsafe_allow_html=True)

        st.markdown(
            f"""
            <div style="background: #EFF3F6; border-radius: 12px; padding: 10px 16px; margin-bottom: 20px; font-size: 13px; color: #1E3A5F;">
                📊 Dari <strong>{len(gejala_dipilih)}</strong> gejala yang dipilih, 
                sistem menemukan <strong>{len(hasil)}</strong> jenis bencana yang teridentifikasi.
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not hasil:
            st.info("😕 Tidak ditemukan pola bencana yang cocok. Coba tambahkan lebih banyak gejala.")
        else:
            for item in hasil:
                render_card(item)

            risiko_tertinggi = hasil[0]["risiko"] if hasil else "Rendah"
            if risiko_tertinggi == "Tinggi":
                st.markdown(
                    """
                    <div style="background: #FEF2F2; border-radius: 16px; padding: 16px; margin-top: 20px; border: 1px solid #FECACA;">
                        <div style="font-weight: 800; color: #DC2626; margin-bottom: 8px;">⚠️ PERINGATAN DARURAT</div>
                        <div style="font-size: 13px; color: #7F1D1D;">
                            Segera cari tempat aman, ikuti instruksi petugas, dan jangan panik! 
                            Hubungi nomor darurat jika membutuhkan bantuan.
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # ── Nomor Darurat dengan CSS Grid (Responsive) ──
            st.markdown('<hr class="custom-divider">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">📞 Nomor Darurat Penting</div>', unsafe_allow_html=True)
            
            st.markdown("""
            <div class="darurat-grid">
                <div class="darurat-card">
                    <div class="darurat-icon">🚨</div>
                    <div class="darurat-label">BPBD</div>
                    <div class="darurat-num">117</div>
                </div>
                <div class="darurat-card">
                    <div class="darurat-icon">🚑</div>
                    <div class="darurat-label">Basarnas</div>
                    <div class="darurat-num">115</div>
                </div>
                <div class="darurat-card">
                    <div class="darurat-icon">🚒</div>
                    <div class="darurat-label">Damkar</div>
                    <div class="darurat-num">113</div>
                </div>
                <div class="darurat-card">
                    <div class="darurat-icon">🏥</div>
                    <div class="darurat-label">Ambulans</div>
                    <div class="darurat-num">118</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Sistem Pakar Identifikasi Bencana Alam &nbsp;·&nbsp; Berbasis Logika If-Then &nbsp;·&nbsp; 2026
</div>
""", unsafe_allow_html=True)