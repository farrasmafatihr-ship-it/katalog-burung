import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Katalog Burung", page_icon="🐦")
st.title("🐦 Katalog Burung Kicau toko Hamat")

try:
    df = pd.read_csv('data_burung1.csv')
    df.columns = df.columns.str.strip() # Hapus spasi di judul kolom
    
    for index, row in df.iterrows():
        st.subheader(row['nama'])
        
        # Ambil nama foto dan hapus spasi yang tidak sengaja terketik
        nama_foto = str(row['foto']).strip()
        
        if os.path.exists(nama_foto):
            st.image(nama_foto, use_container_width=True)
        else:
            st.error(f"⚠️ File '{nama_foto}' tidak ada di folder. Cek besar kecil hurufnya!")
            
        st.info(f"💰 Harga: Rp {row['harga']} | 📁 Kategori: {row['kategori']}")
        st.write(f"📊 Stok: {row['stock']} | ✅ Status: {row['status']}")
        st.divider()

except Exception as e:
    st.error(f"Ada error: {e}")