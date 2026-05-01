import streamlit as st
from streamlit_option_menu import option_menu

# Konfigurasi halaman
st.set_page_config(page_title="Bumi Armasta", layout="centered")

# Styling sederhana
st.markdown("""
<style>
body {
    background-color: #fffaf0;
}
.stButton > button {
    background-color: #25D366;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar menu
menu = st.sidebar.radio("Navigasi", ["Beranda", "Produk", "Pesan", "Tentang"])

# ================= BERANDA =================
if menu == "Beranda":
    st.title("Bumi Armasta")
    st.subheader("Tahu Sumedang Renyah & Fresh")

    st.image("https://cdn.pixabay.com/photo/2017/06/02/18/24/tofu-2367027_640.jpg")

    st.write("""
    Selamat datang di Bumi Armasta!
    
    Kami menyediakan tahu Sumedang berkualitas tinggi,
    dibuat setiap hari tanpa pengawet.
    """)

    st.link_button("Pesan Sekarang via WhatsApp",
                   "https://wa.me/6281234567890?text=Saya ingin pesan tahu")

# ================= PRODUK =================
elif menu == "Produk":
    st.title("Produk Kami")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.image("https://cdn.pixabay.com/photo/2017/06/02/18/24/tofu-2367027_640.jpg")
        st.subheader("Tahu Mentah")
        st.write("Rp 20.000")

    with col2:
        st.image("https://cdn.pixabay.com/photo/2016/03/05/19/02/fried-tofu-1238247_640.jpg")
        st.subheader("Tahu Goreng")
        st.write("Rp 25.000")

    with col3:
        st.image("https://cdn.pixabay.com/photo/2016/03/05/19/02/fried-tofu-1238247_640.jpg")
        st.subheader("Paket Oleh-oleh")
        st.write("Rp 50.000")

# ================= PESAN =================
elif menu == "Pesan":
    st.title("Form Pemesanan")

    nama = st.text_input("Nama")
    produk = st.selectbox("Pilih Produk", ["Tahu Mentah", "Tahu Goreng", "Paket Oleh-oleh"])
    jumlah = st.number_input("Jumlah", min_value=1, step=1)

    if st.button("Pesan via WhatsApp"):
        pesan = f"Saya ingin pesan {produk} sebanyak {jumlah} atas nama {nama}"
        link = f"https://wa.me/6281234567890?text={pesan.replace(' ', '%20')}"
        st.success("Klik link di bawah untuk melanjutkan:")
        st.markdown(f"[Kirim ke WhatsApp]({link})")

# ================= TENTANG =================
elif menu == "Tentang":
    st.title("Tentang Bumi Armasta")

    st.write("""
    Bumi Armasta adalah UMKM yang bergerak di bidang produksi tahu Sumedang.
    
    Keunggulan kami:
    - Fresh setiap hari
    - Tanpa pengawet
    - Rasa autentik
    """)

    st.write("Lokasi: Sumedang, Jawa Barat")