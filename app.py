import streamlit as st
import pandas as pd
import requests
import re
import ast
import io
from streamlit_option_menu import option_menu

# --- CONFIGURASI HALAMAN ---
st.set_page_config(page_title="GeoText Pro", page_icon="🚀", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    /* Paksa semua elemen balik ke standar terang */
    :root {
        --primary-color: #007bff;
        --background-color: #ffffff;
        --secondary-background-color: #f8f9fa;
        --text-color: #000000;
    }

    /* Bikin teks bener-bener item pekat & background putih bersih */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: white !important;
        color: black !important;
    }

    /* Pastiin label input gak ilang */
    label, p, span, .stMarkdown {
        color: black !important;
        font-weight: 600 !important;
    }

    /* Tombol sidebar biar gede dan responsif */
    .nav-link {
        height: 55px !important;
        margin-bottom: 8px !important;
        border: 1px solid #e0e0e0 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI LOGIC (MAP SCRAPER) ---
def extract_coords_from_url(url):
    regex_at = r'@(-?\d+\.\d+),(-?\d+\.\d+)'
    regex_3d4d = r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)'
    match_at = re.search(regex_at, url)
    match_3d = re.search(regex_3d4d, url)
    if match_at:
        lat, lon = match_at.groups()
        return float(lat), float(lon)
    elif match_3d:
        lat, lon = match_3d.groups()
        return float(lat), float(lon)
    return None, None

def get_places_from_osm(lat, lon, rad):
    overpass_url = "https://overpass.kumi.systems/api/interpreter"
    query = f"[out:json][timeout:90];(nwr(around:{rad}, {lat}, {lon})[~'.'~'.'];);out center;"
    try:
        response = requests.get(overpass_url, params={'data': query}, timeout=100)
        return response.json().get('elements', [])
    except:
        return None

def clean_my_map_data(raw_elements):
    list_data = []
    for item in raw_elements:
        tags = item.get('tags', {})
        lat = item.get('lat') or item.get('center', {}).get('lat')
        lon = item.get('lon') or item.get('center', {}).get('lon')
        if not lat or not lon: continue
        if 'highway' in tags or 'waterway' in tags: continue
        name = tags.get('name')
        if not name or name == 'Unnamed / Non-Business': continue
        category = tags.get('amenity') or tags.get('shop') or tags.get('building') or 'Other'
        if category.lower() in ['yes', 'wall', 'fence', 'tree', 'pole']: continue
        if category.lower() == 'other':
            better_cat = tags.get('office') or tags.get('tourism') or tags.get('leisure')
            if better_cat: category = better_cat
        list_data.append({
            'Name': name,
            'Category': category.replace('_', ' ').title(),
            'Latitude': lat, 'Longitude': lon,
            'Address': f"{tags.get('addr:street', '')} {tags.get('addr:housenumber', '')}".strip() or 'N/A'
        })
    return pd.DataFrame(list_data)

# --- FUNGSI LOGIC (TEXT EXTRACTOR) ---
def clean_product(prod_text):
    if ':' in str(prod_text):
        prod_text = str(prod_text).split(':')[-1]
    return str(prod_text).strip().split(' ')[0].title()

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: black;'>MENU</h2>", unsafe_allow_html=True)
    selected = option_menu(
        menu_title=None, # Hilangkan judul menu biar bersih
        options=["Map Scrapper", "Text Extractor"],
        icons=["map", "chat-left-text"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#f8f9fa"},
            "icon": {"color": "#444", "font-size": "22px"}, 
            "nav-link": {
                "font-size": "18px", 
                "text-align": "left", 
                "margin":"5px", 
                "color": "black",
                "font-weight": "600"
            },
            "nav-link-selected": {"background-color": "#088e41", "color": "white"},
        }
    )
    st.divider()
    st.caption("v2.1 High Contrast Edition")

# --- HALAMAN 1: MAP SCRAPPING ---
if selected == "Map Scrapper":
    st.header("📍 Map Scrapper")
    st.write("Extract data tempat tanpa keyword.")
    
    with st.container():
        col1, col2 = st.columns([3, 1])
        with col1:
            url_input = st.text_input("Paste Link Google Maps:", placeholder="https://www.google.com/maps/...")
        with col2:
            radius = st.number_input("Radius (m):", min_value=100, value=300, step=100)
        
        if st.button("🚀 Jalankan Scraper"):
            if url_input:
                with st.spinner("Processing..."):
                    lat, lon = extract_coords_from_url(url_input)
                    if lat and lon:
                        raw = get_places_from_osm(lat, lon, radius)
                        if raw:
                            df_final = clean_my_map_data(raw)
                            st.success(f"Dapet {len(df_final)} tempat!")
                            st.map(df_final.rename(columns={'Latitude':'lat', 'Longitude':'lon'}))
                            st.dataframe(df_final, use_container_width=True)
                            st.download_button("📥 Download CSV", df_final.to_csv(index=False), "data_map.csv")
                        else: st.error("Gagal ambil data OSM.")
                    else: st.error("Koordinat gak ketemu.")
            else: st.warning("Isi URL dulu!")

# --- HALAMAN 2: TEXT EXTRACTOR WA ---
elif selected == "Text Extractor":
    st.header("📝 Text Extractor WA")
    st.write("Format data Excel/CSV jadi text WhatsApp rapi per Outlet.")
    
    with st.container():
        uploaded_file = st.file_uploader("Upload File Excel/CSV", type=["csv", "xlsx"])
        
        if uploaded_file:
            if uploaded_file.name.endswith('.csv'):
                df_wa = pd.read_csv(uploaded_file)
            else:
                df_wa = pd.read_excel(uploaded_file)
                
            df_wa.columns = df_wa.columns.str.strip().str.lower()
            
            # Validasi Kolom (Cek apakah kolom wajib ada)
            required_cols = ['outlet', 'customer nm', 'sub produk', 'no kontrak']
            missing = [c for c in required_cols if c not in df_wa.columns]
            
            if missing:
                st.error(f"Kolom berikut tidak ditemukan: {', '.join(missing)}")
            else:
                if st.button("Generate Text WhatsApp"):
                    df_wa = df_wa.sort_values('outlet')
                    grouped = df_wa.groupby('outlet')
                    
                    whatsapp_text = ""
                    for i, (outlet_name, group) in enumerate(grouped, 1):
                        clean_outlet = str(outlet_name).replace("UPC ", "").replace("CP ", "").title()
                        whatsapp_text += f"{i}. {clean_outlet}\n"
                        
                        for _, row in group.iterrows():
                            customer = str(row['customer nm']).title()
                            produk = clean_product(row['sub produk'])
                            no_kontrak = row['no kontrak']
                            whatsapp_text += f"- {customer} {produk} (No. Kontrak: {no_kontrak})\n"
                        whatsapp_text += "\n"
                    
                    st.subheader("Hasil Format Text:")
                    st.text_area("Copy text di bawah ini:", value=whatsapp_text, height=400)
                    st.download_button("📥 Download .txt", whatsapp_text, "format_wa.txt")