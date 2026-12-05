import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Explore The world",
    page_icon="🌍",
    layout="wide",
    menu_items={
        "About": "Jelajahi Dunia Yang Penuh Keindahan"
    }
)
data_destinasi = [
    {
        "nama": "Colosseum",
        "rating": 4.8,
        "gambar": "Colosseum.jpg",
        "kategori": "History"
    },
    {
        "nama": "Gret Wall / Tembok Besar China",
        "rating": 4.8,
        "gambar": "Gret Wall.jpg",
        "kategori": "History"
    },
    {
        "nama": "Menara Eiffel",
        "rating": 4.8,
        "gambar": "Eiffel.jpg",
        "kategori": "History, Others"
    },
    {
        "nama": "Istanbull",
        "rating": 4.8,
        "gambar": "Istanbul.jpg",
        "kategori": "City"
    },
    {
        "nama": "Sagrada Familia",
        "rating": 4.8,
        "gambar": "Sagrada.jpg",
        "kategori": "History, Others"
    },
    {
        "nama":"Brandenburg Gate",
        "rating": 4.7,
        "gambar": "Brandenburg Gate.jpg",
        "kategori": "History"
    }
]
with st.container(border=True):
    col1, col2, col3= st.columns([1, 3, 1])

    with col2:
        st.title("EXPLORE THE WORLD", text_alignment="center")
        st.header("Menjelajahi dunia, pengalaman yang tak terlupakan", text_alignment="center")

        cari = st.text_input(
            label="Pencarian",
            placeholder="🔍︎ Cari tempat wisata...",
            label_visibility="collapsed"
        )

        if cari:
            hasil_pencarian = [
                item for item in data_destinasi 
                if cari.lower() in item["nama"].lower()
            ]

            if hasil_pencarian:
                st.write("Hasil Pencarian:")
                for tempat in hasil_pencarian:
                    st.image(tempat["gambar"], caption=f"{tempat["nama"]} | {tempat["rating"]}")
            else:
                st.warning("Tempat wisata tidak ditemukan.")

st.image("Homeimage.jpg", use_container_width=True)

st.write("")

st.header("Kategori")
col4, col5, col6, col7, col8 = st.columns(5)
kategori_dipilih = None
with col4:
    if st.button("△ Mountain", use_container_width=True):
        kategori_dipilih = "Mountain"
with col5:
    if st.button("🏛︎ History", use_container_width=True):
        kategori_dipilih = "History"
with col6:
    if st.button("🏙︎ City", use_container_width=True):
        kategori_dipilih = "City"
with col7:
    if st.button("❀ Nature", use_container_width=True):
        kategori_dipilih = "Nature"
with col8:
    if st.button("••• Others,", use_container_width=True):
        kategori_dipilih = "Others"

if kategori_dipilih:
    st.subheader(f"kategori_dipilih")
    hasil_kategori = [
        item for item in data_destinasi 
        if kategori_dipilih.lower() in item["kategori"].lower()
    ]

    if hasil_kategori:
        for tempat in hasil_kategori:
            st.image(tempat["gambar"], caption=f"{tempat["nama"]} | {tempat["rating"]}")
    else:
        st.info(f"Belum ada data wisata untuk kategori {kategori_dipilih}.")
                    
st.write()

judul_col, lainnya_col = st.columns([4, 1])
with judul_col:
    st.subheader("Paling Populer")
with lainnya_col:
    klik_lihat = st.button("Lihat Lainnya", use_container_width=True)

pop1, pop2, pop3 = st.columns(3)

with pop1:
    with st.container(border=True, height=400):
        st.caption("⭐ 4.8")
        st.image("Colosseum.jpg", use_container_width=True)
        st.markdown("**Colosseum**")
        st.caption("Mulai dari Rp 330.000")
with pop2:
    with st.container(border=True, height=400):
        st.caption("⭐ 4.8")
        st.image("Gret Wall.jpg", use_container_width=True)
        st.markdown("**Gret Wall/ Tembok Besar China**")
        st.caption("Mulai dari Rp 330.000")
with pop3:
    with st.container(border=True, height=400):
        st.caption("⭐ 4.7")
        st.image("Eiffel.jpg", use_container_width=True)
        st.markdown("**Menara Eiffel**")
        st.caption("Mulai dari Rp 90.000")

if klik_lihat:
    pop4, pop5, pop6= st.columns(3)

    with pop4:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.8")
            st.image("Istanbul.jpg", use_container_width=True)
            st.markdown("**Istanbull**")
            st.caption("Mulai dari Rp 450.000")
    with pop5:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.8")
            st.image("Sagrada.jpg", use_container_width=True)
            st.markdown("**Sagrada Familia**")
            st.caption("Mulai dari Rp 635.000")
    with pop6:
        with st.container(border=True, height=400):
            st.caption("⭐ 4.7")
            st.image("Brandenburg Gate.jpg", use_container_width=True)
            st.markdown("**Brandenburg Gate**")
            st.caption("Mulai dari Rp 0")

with st.container(border=True):
    kol1, kol2, kol3= st.columns([1, 3, 1])

    with kol2:
        st.write("© 2026 Explore The World | Dikembangkan oleh Kelompok 10 — Project Dasar-Dasar Pemrograman")