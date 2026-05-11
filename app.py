import streamlit as st
import random
from collections import Counter
import pandas as pd

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Prediksi Pola Angka Warna", layout="wide")

# --- STYLE CSS UNTUK WARNA ---
st.markdown("""
    <style>
    .genap-kecil { color: #00FF00; font-weight: bold; } /* Hijau */
    .ganjil-kecil { color: #00BFFF; font-weight: bold; } /* Biru */
    .genap-besar { color: #FFFF00; font-weight: bold; } /* Kuning */
    .ganjil-besar { color: #FF4500; font-weight: bold; } /* Merah */
    .angka-box { font-family: monospace; font-size: 18px; letter-spacing: 2px; }
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI LOGIKA WARNA ---
def get_color_info(char):
    val = int(char)
    if val in [0, 2, 4]:
        return 'HIJAU', 'genap-kecil'
    elif val in [1, 3]:
        return 'BIRU', 'ganjil-kecil'
    elif val in [6, 8]:
        return 'KUNING', 'genap-besar'
    elif val in [5, 7, 9]:
        return 'MERAH', 'ganjil-besar'
    return None, None

def format_html_angka(angka_str):
    html_res = '<span class="angka-box">'
    for char in angka_str:
        _, class_name = get_color_info(char)
        html_res += f'<span class="{class_name}">{char}</span>'
    html_res += '</span>'
    return html_res

# --- UI APLIKASI ---
st.title("📊 Multi-Color Pattern Analyzer")
st.subheader("Analisis Genap/Ganjil & Besar/Kecil")

# Input Data
data_raw = st.text_area("Tempel Riwayat Angka (4 Digit):", placeholder="Contoh: 1234 5678 9012...", height=200)

if data_raw:
    deret = data_raw.split()
    list_pola = []
    
    for item in deret:
        if len(item) == 4 and item.isdigit():
            pola = tuple(get_color_info(c)[0] for c in item)
            list_pola.append(pola)

    if list_pola:
        col1, col2 = st.columns([1, 2])

        with col1:
            st.write("### 📈 Rasio Pola Terkuat")
            counts = Counter(list_pola)
            total = len(list_pola)
            pola_terurut = counts.most_common()

            # Tabel Statistik
            stat_data = []
            for pola, freq in pola_terurut[:10]:
                pola_label = "-".join([p[0] for p in pola]) # Singkatan H-B-K-M
                persen = f"{(freq/total)*100:.1f}%"
                stat_data.append([pola_label, freq, persen])
            
            df = pd.DataFrame(stat_data, columns=["Pola", "Muncul", "Persen"])
            st.table(df)

        with col2:
            st.write("### 🎯 100 Prediksi Berdasarkan Tren")
            
            # Grup angka untuk generator
            GRUP = {
                'HIJAU': ['0', '2', '4'], 'BIRU': ['1', '3'],
                'KUNING': ['6', '8'], 'MERAH': ['5', '7', '9']
            }

            # Algoritma Prediksi
            hot_pola = pola_terurut[0][0]
            trend_akhir = list_pola[-10:]
            cold_pola = pola_terurut[-1][0]

            results_html = []
            for i in range(100):
                if i < 50: # 50% Hot
                    target = hot_pola
                elif i < 85: # 35% Trend/Random History
                    target = random.choice(list_pola)
                else: # 15% Cold
                    target = cold_pola
                
                angka_pred = "".join(random.choice(GRUP[p]) for p in target)
                results_html.append(format_html_angka(angka_pred))

            # Tampilkan dalam grid
            for i in range(0, 100, 5):
                cols = st.columns(5)
                for j in range(5):
                    if i + j < 100:
                        cols[j].markdown(results_html[i+j], unsafe_allow_html=True)
    else:
        st.error("Format data tidak valid. Masukkan deret angka 4 digit.")

else:
    st.info("Silakan masukkan data riwayat angka untuk memulai analisis.")

# --- FOOTER ---
st.markdown("---")
st.caption("Aturan Warna: Hijau (024), Biru (13), Kuning (68), Merah (579)")
