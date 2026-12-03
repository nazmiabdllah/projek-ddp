import streamlit as st
import pandas as pd

st.image("Homeimage.jpg")
st.write("Sambutan & Banner Utama: Judul aplikasi, kalimat pengantar, dan foto pemandangan yang menarik perhatian sebagai pembuka.")
st.write("""
Jelajahi keindahan dunia dan temukan destinasi wisata yang menakjubkan.
Dari pegunungan yang meah hingga pantai yang indah, 
setiap perjalanan memiliki cerita.
""")

# Data Destinasi 
data_destinasi = [
    {
        "nama": "Colosseum",
        "negara": "Italia",
        "populer": "True",
        "lat": 41.8902,
        "lon": 12.4922,
        "deskripsi": (
            "Amfiteater oval terbesar yang pernah dibangun pada masa Kekaisaran Romawi, selesai pada tahun 80 Masehi di bawah pemerintahan Kaisar Titus. Bangunan dari batu travertin dan beton ini mampu menampung hingga 50.000–80.000 penonton pada masanya untuk menyaksikan pertunjukan gladiator, perburuan hewan eksotis, dan drama klasik. Saat ini, Colosseum berdiri sebagai simbol kejayaan teknik arsitektur Romawi kuno dan salah satu dari 7 Keajaiban Dunia Baru."
        )
    },
    {
        "nama": "Gret Wall / Tembok Besar China",
        "negara": "Tiongkok, China",
        "populer": "True",
        "lat": 40.4319,
        "lon": 116.5704,
        "deskripsi": (
            "Rangkaian benteng pertahanan batu, bata, dan tanah padat terpanjang di dunia yang membentang lebih dari 21.000 kilometer melintasi pegunungan dan gurun di Tiongkok utara. Dibangun dan disambungkan oleh berbagai dinasti sejak abad ke-7 SM (terutama pada era Dinasti Ming) untuk melindungi perbatasan kekaisaran dari serangan bangsa nomaden. Bagian seperti Badaling dan Mutianyu di dekat Beijing menjadi titik paling populer."
        )
    },
    {
        "nama": "Menara Eiffel",
        "negara": "Prancis",
        "populer": "True",
        "lat": 48.8584,
        "lon": 2.2945,
        "deskripsi": (
             "Menara besi setinggi 330 meter yang dirancang oleh insinyur Gustave Eiffel dan selesai dibangun pada tahun 1889 sebagai pintu masuk Pameran Dunia (Exposition Universelle). Awalnya sempat menuai kritik dari kalangan seniman Paris, menara ini kini menjadi ikon budaya global yang paling dikenali dan simbol romantis kota Paris. Pengunjung dapat naik ke tiga tingkat observasi untuk menikmati panorama kota Paris 360 derajat, terutama saat menara berkilau dengan ribuan lampu setiap malam."
        )
    },
    {
        "nama": "Istanbull",
        "negara": "Turkie",
        "populer": "True",
        "lat": 41.0082,
        "lon": 28.9784,
        "deskripsi": (
            "Kota metropolitan bersejarah yang unik karena wilayahnya membentang di dua benua sekaligus, yaitu Eropa dan Asia, yang dipisahkan oleh Selat Bosporus. Pernah menjadi ibu kota bagi tiga kekaisaran besar (Romawi, Bizantium, dan Ottoman), Istanbul menyimpan perpaduan budaya Timur dan Barat yang kental. Daya tarik utamanya meliputi mahakarya arsitektur seperti Hagia Sophia, Masjid Biru (Blue Mosque), Istana Topkapi, serta pasar tradisional tertua dan terbesar, Grand Bazaar."
        )
    },
    {
        "nama": "Sagrada Familia",
        "negara": "Spanyol",
        "populer": "True",
        "lat": 41.4036,
        "lon": 2.1744,
        "deskripsi": (
            "Basilika Katolik Roma raksasa yang dirancang oleh arsitek legendaris Antoni Gaudí. Pembangunan gereja ini dimulai pada tahun 1882 dan terkenal karena proses konstruksinya yang berlangsung lebih dari satu abad. Sagrada Familia memadukan gaya Gotik dan Art Nouveau dengan bentuk-bentuk organik yang terinspirasi dari alam, seperti pilar menyerupai batang pohon serta kaca patri warna-warni yang menciptakan efek cahaya dramatis di bagian interiornya."
        )
    }
]

df = pd.DataFrame(data_destinasi)

if "tamapilan" not in st.session_state:
    st.session_state.tampilan = "Populer"

# Tombol ajakan
col1, col2 = st.columns(2)
with col1:
    if st.button("Lihat Destinasi Populer", use_container_width= True):
        st.session_state.tampilan = "populer"
with col2:
    if st.button("Lihat Deskripsi", use_container_width= True):
        st.session_state.tampilan = "deskripsi"

st.divider()

# 4. Logika untuk menampilkan konten sesuai tombol yang diklik
if st.session_state.tampilan == "populer":
  st.subheader("🔥 5 Destinasi Paling Populer")
  st.write(df)
