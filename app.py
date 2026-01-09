import streamlit as st
import pandas as pd
import requests
import re
import ast
import time

# --- LOGIC FUNCTIONS ---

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
    query = f"""
    [out:json][timeout:90];
    (
      nwr(around:{rad}, {lat}, {lon})[~"."~"."];
    );
    out center;
    """
    response = requests.get(overpass_url, params={'data': query}, timeout=100)
    if response.status_code == 200:
        return response.json().get('elements', [])
    return None

def clean_my_map_data(raw_elements):
    list_data = []
    for item in raw_elements:
        tags = item.get('tags', {})
        lat = item.get('lat') or item.get('center', {}).get('lat')
        lon = item.get('lon') or item.get('center', {}).get('lon')
        
        if not lat or not lon: continue
        
        # Filtering logic
        if 'highway' in tags or 'waterway' in tags: continue
        name = tags.get('name')
        if not name or name == 'Unnamed / Non-Business': continue
        
        category = tags.get('amenity') or tags.get('shop') or tags.get('building') or 'Other'
        if category.lower() in ['yes', 'wall', 'fence', 'tree', 'pole']: continue
        
        # category lookup
        if category.lower() == 'other':
            better_cat = tags.get('office') or tags.get('tourism') or tags.get('leisure')
            if better_cat: category = better_cat
            
        list_data.append({
            'Name': name,
            'Category': category.replace('_', ' ').title(),
            'Latitude': lat,
            'Longitude': lon,
            'Address': f"{tags.get('addr:street', '')} {tags.get('addr:housenumber', '')}".strip() or 'N/A'
        })
    return pd.DataFrame(list_data)

# --- UI STREAMLIT ---

st.set_page_config(page_title="Map Scraper POI", page_icon="📍", layout="wide")

st.title("📍 Geo-Radius POI Scraper")
st.markdown("Tarik semua data tempat di sekitar koordinat tanpa keyword (OpenStreetMap Data).")

# Sidebar untuk Input
with st.sidebar:
    st.header("Konfigurasi")
    url_input = st.text_input("Paste Link Google Maps:", placeholder="https://www.google.com/maps/...")
    radius = st.slider("Radius (Meter):", min_value=100, max_value=2000, value=300, step=100)
    
    start_button = st.button("🚀 Mulai Scraping", use_container_width=True)

if start_button:
    if not url_input:
        st.error("Woi, masukin dulu link Google Maps-nya!")
    else:
        with st.status("Sedang memproses...", expanded=True) as status:
            # 1. Extract Coords
            st.write("Extracting coordinates dari URL...")
            lat, lon = extract_coords_from_url(url_input)
            
            if lat and lon:
                st.success(f"Koordinat ditemukan: {lat}, {lon}")
                
                # 2. Fetch Data
                st.write("Menghubungi Overpass API (OSM)...")
                raw_data = get_places_from_osm(lat, lon, radius)
                
                if raw_data:
                    # 3. Cleaning
                    st.write("Membersihkan data 'sampah' (Jalan/Gang/Unnamed)...")
                    df_cleaned = clean_my_map_data(raw_data)
                    
                    status.update(label="Selesai!", state="complete", expanded=False)
                    
                    # --- DISPLAY RESULTS ---
                    st.divider()
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Total Mentah", len(raw_data))
                    col2.metric("Total Bersih (POI)", len(df_cleaned))
                    col3.metric("Data Dibuang", len(raw_data) - len(df_cleaned))
                    
                    # Map Visualization
                    st.subheader("🗺️ Peta Lokasi Terdeteksi")
                    map_df = df_cleaned[['Latitude', 'Longitude']].rename(columns={'Latitude': 'lat', 'Longitude': 'lon'})
                    st.map(map_df)
                    
                    # Table & Download
                    st.subheader("📋 Preview Data")
                    st.dataframe(df_cleaned, use_container_width=True)
                    
                    csv = df_cleaned.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Download CSV Hasil Bersih",
                        data=csv,
                        file_name=f"scrape_radius_{radius}m.csv",
                        mime='text/csv',
                    )
                else:
                    st.error("Gagal ambil data dari server. Coba lagi nanti.")
            else:
                st.error("Link Google Maps gak valid. Pake link panjang ya!")

else:
    st.info("Silakan masukkan URL Google Maps di sidebar dan klik tombol Start.")