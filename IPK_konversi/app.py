# app.py
import streamlit as st

def hitung_luas(panjang, lebar):
    """Menghitung Luas = Panjang * Lebar"""
    luas = panjang * lebar
    return luas

# --- Tampilan Streamlit ---

st.title('📐 Penghitung Luas Persegi Panjang')
st.markdown('Aplikasi sederhana untuk menghitung luas persegi panjang.')

# Input menggunakan komponen Streamlit
panjang = st.number_input('Masukkan Panjang:', min_value=0.0, format="%.2f")
lebar = st.number_input('Masukkan Lebar:', min_value=0.0, format="%.2f")

# Tombol untuk memicu perhitungan
if st.button('Hitung Luas'):
    if panjang > 0 and lebar > 0:
        # Panggil fungsi
        hasil_luas = hitung_luas(panjang, lebar)
        
        # Output menggunakan komponen Streamlit
        st.success(f'✅ Luas Persegi Panjang adalah: **{hasil_luas:.2f}**')
        
        st.balloons()
    else:
        st.warning('⚠️ Panjang dan Lebar harus lebih besar dari 0.')