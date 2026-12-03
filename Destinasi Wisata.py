import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu

import background as fg


# NAVIGASI KIRI
st.sidebar.title("Explore The World")
st.sidebar.caption("Discover the Beauty of the World")

with st.sidebar:
    opsi = option_menu("Menu",['🏠Home','🌎Destinasi Wisata','🏛️Budaya & Kuliner','ℹ️Tentang Kami'],
        menu_icon="display",default_index=0)

# KONTEN HALAMAN
if opsi == "🏠Home":
    st.title("Explore The World🌍",text_alignment="center")
    st.write("Selamat datang di aplikasi wisata dunia!")

elif opsi == "🌎Destinasi Wisata":
    st.title("🌎Destinasi Wisata",text_alignment="center")
    st.subheader("Temukan destinasi wisata luar negeri.",icon="✈️")

    list_wisata = (st.selectbox("", ["", "Perancis", "Spanyol", "Amerika Serikat", "Italia", "Turki",
                    "Meksiko", "Cina", "Inggris Raya", "Jerman", "Jepang"]))

    if list_wisata == "Perancis":
        fg.set_url_background("https://images.unsplash.com/photo-1502602898657-3e91760cbb34")
        st.title("FRANCE",text_alignment="center")
        st.subheader("Eiffel Tower", text_alignment="left",icon="🗼")

        perancis = pd.DataFrame(
            {"lat":[48.8584],
             "lon":[2.2945]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(perancis,height=400)
        with info:
            st.image("gambar/eiffel1.jpg",width=224)

        if st.button("Baca Deskripsi"):
                teks = '''menara Eiffel adalah menara besi yang terletak di Champ de Mars, Paris, Prancis. Menara ini dibangun pada tahun 1889 sebagai pintu masuk untuk 
                Pameran Dunia (Exposition Universelle) dan dinamai sesuai dengan insinyur Gustave Eiffel, yang perusahaannya merancang dan membangunnya. Menara ini memiliki 
                ketinggian sekitar 330 meter dan menjadi salah satu ikon paling terkenal di dunia serta simbol kota Paris.'''
                st.write_stream(fg.stream_per_huruf(teks))
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/eiffel2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/eiffel4.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/eiffel3.jpg",caption="Malam Hari")

        st.write("Ingin Kesana? Masukkan Estimasi Budget Kamu Dibawah Ini Yaa!!😍")
        kategori_budget = st.text_input("Kategori Budget( Murah/Menengah/Mahal ) :",icon="💰",placeholder="Masukkan Disini")
        match kategori_budget:
            case "Murah" | "murah":
                data_biaya={
                    "Total Estimasi":["Rp26-27 Juta"],
                    "Tranportasi":["Pesawat PP Rp10-14 Juta"],
                    "Penginapan":["500Rb-1Jt/Malam (Auberge De Jeunesse Le D'artagnan)"],
                    "Makan":["Rp4-6 Juta (Boulangerie Bistrot Baguette)"]
                }
                st.table(data_biaya)
            case "Menengah" | "menengah":
                data_biaya={
                    "Total Estimasi":["Rp35-55 Juta"],
                    "Transportasi": ["Pesawat Full Service PP Rp16-23 Juta"],
                    "Penginapan": ["Hotel Bintang 3-4 (Bistrot Richelieu, Le Procope)"],
                    "Makan": ["Bistrot Café de Paris"],
                }
                st.table(data_biaya)
            case "Mahal" | "mahal":
                data_biaya={
                    "Total Estimasi": ["Rp90-200+ Juta"],
                    "Transportsi": ["Pesawat Business Class PP + TGV Kelas 1"],
                    "Penginapan": ["Hôtel Plaza Athénée"],
                    "Makan": ["Restaurant Guy Savoy, Aldehyde"],
                }
                st.table(data_biaya)
     
    if list_wisata == "Spanyol":
        fg.set_url_background("https://images.unsplash.com/photo-1635543125652-996006e12e17")
        st.title("SPAIN",text_alignment="center")
        st.subheader("Sagrada Familia", text_alignment="left",icon="⛪")
        spanyol = pd.DataFrame(
            {"lat":[41.4036],
             "lon":[2.1744]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map(spanyol,height=400)
        with info:
            st.image("gambar/spanyol1.jpg",width=315)
        st.subheader("sebuah gereja Katolik Roma raksasa yang belum selesai di Barcelona, Spanyol, dan merupakan mahakarya paling terkenal dari arsitek Antoni Gaudí.",text_alignment="center")
        gam1, gam2, gam3 = st.columns(3)
        with gam1:
            st.image("gambar/spanyol2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/spanyol3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/spanyol4.jpg",caption="Malam Hari")

    if list_wisata == "Amerika Serikat":
        fg.set_url_background("https://images.unsplash.com/photo-1531694611353-d4758f86fa6d")
        st.title("UNITED STATES",text_alignment="center")
        st.subheader("Grand Canyon", text_alignment="left",icon="🏞️")
        amerika = pd.DataFrame(
            {"lat":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("gambar/grand canyon1.jpg")
        st.subheader("Grand Canyon adalah ngarai tebing terjal raksasa yang diukir oleh aliran Sungai Colorado di negara bagian Arizona, Amerika Serikat.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1 :
            st.image("gambar/grand canyon2.jpg",caption="Siang Hari")
        with gam2 :
            st.image("gambar/grand canyon3.jpg",caption="Sore Hari")
        with gam3 :
            st.image("gambar/grand canyon4.jpg",caption="Malam Hari")

    if list_wisata == "Italia":
        fg.set_url_background("https://images.unsplash.com/photo-1514896856000-91cb6de818e0")
        st.title("ITALY",text_alignment="center")
        st.subheader("Colosseum", text_alignment="left",icon="🏟️")
        italia = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("gambar/colloseum1.jpg")
        st.subheader("Colosseum (juga dikenal sebagai Amfiteater Flavian) adalah amfiteater batu oval terbesar yang pernah dibangun pada masa Kekaisaran Romawi, terletak di pusat kota Roma, Italia.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/colloseum2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/colloseum3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/colloseum4.jpg",caption="Malam Hari")

    if list_wisata == "Turki":
        fg.set_url_background("https://images.unsplash.com/photo-1626956291772-3aa243614fd0")
        st.title("TURKEY",text_alignment="center")
        st.subheader("Istanbul", text_alignment="left",icon="🕌")
        Turki = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("gambar/istanbul1.jpg")
        st.subheader("kota terbesar dan pusat ekonomi, budaya, serta sejarah di Turki yang unik karena membentang melintasi dua benua sekaligus—Eropa dan Asia—yang dipisahkan oleh Selat Bosphorus.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/istanbul2.jpg",caption="Siang Hari")
        with gam2:
            st.image("gambar/istanbul3.jpg",caption="Sore Hari")
        with gam3:
            st.image("gambar/istanbul4.jpg",caption="Malam Hari")
        

    if list_wisata == "Meksiko":
        fg.set_url_background("https://images.unsplash.com/photo-1695385246146-1e12a7479410")
        st.title("MEXICO",text_alignment="center")
        st.subheader("Chichen Itza", text_alignment="left",icon="🔺")
        italia = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("gambar/Chichen Itza1.jpg")
        st.subheader("kompleks reruntuhan kota kuno peradaban Maya yang sangat besar dan terawat baik, terletak di Semenanjung Yucatán, Meksiko.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("gambar/Chichen Itza2.jpg")
        with gam2:
            st.image("gambar/Chichen Itza3.jpg")
        with gam3:
            st.image("gambar/Chichen Itza4.jpg")
        

    if list_wisata == "Cina":
        fg.set_url_background("https://images.unsplash.com/photo-1608037521244-f1c6c7635194")
        st.title("CHINA",text_alignment="center")
        st.subheader("Great Wall of China", text_alignment="left",icon="🧱")
        Cina = pd.DataFrame(
            {"let":[],
             "lon":[]}
            )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("")
        st.subheader("(Great Wall of China) adalah serangkaian sistem benteng pertahanan kuno raksasa yang membentang melintasi pegunungan dan gurun di Tiongkok bagian utara.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("")
        with gam2:
            st.image("")
        with gam3:
            st.image("")
        

    if list_wisata == "Inggris Raya":
        fg.set_url_background("https://images.unsplash.com/photo-1633894914370-6935b23ccbce")
        st.title("UNITED KINGDOM",text_alignment="center")
        st.subheader("Tower of London", text_alignment="left",icon="🏰")
        inggris_raya = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("")
        st.subheader("adalah kompleks kastil dan benteng bersejarah di tepi utara Sungai Thames, pusat kota London, Inggris.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("")
        with gam2:
            st.image("")
        with gam3:
            st.image("")
        

    if list_wisata == "Jepang":
        fg.set_url_background("https://images.unsplash.com/photo-1526481280693-3bfa7568e0f3")
        st.title("JAPAN",text_alignment="center")
        st.subheader("Fuji", text_alignment="left",icon="🗻")
        jepang = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("")
        st.subheader("gunung berapi kerucut aktif yang merupakan puncak tertinggi di Jepang, terletak di perbatasan Prefektur Shizuoka dan Yamanashi, sekitar 100 km di sebelah barat daya Tokyo.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("")
        with gam2:
            st.image("")
        with gam3:
            st.image("")
        

    if list_wisata == "Jerman":
        fg.set_url_background("https://images.unsplash.com/photo-1560969184-10fe8719e047")
        st.title("GERMANY",text_alignment="center")
        st.subheader("Brandenburg Gate", text_alignment="left",icon="🏛️")
        italia = pd.DataFrame(
            {"let":[],
             "lon":[]}
        )
        peta, info = st.columns([6, 4])
        with peta:
            st.map()
        with info:
            st.image("")
        st.subheader("(Brandenburger Tor) adalah monumen gerbang kota bergaya neoklasik abad ke-18 yang menjadi ikon paling terkenal di Berlin, Jerman.",text_alignment="center")
        gam1,gam2,gam3 = st.columns(3)
        with gam1:
            st.image("")
        with gam2:
            st.image("")
        with gam3:
            st.image("")
        

    elif list_wisata == "":
        st.info("disclaimer: Aplikasi ini masih dalam tahap pengembangan. Beberapa destinasi wisata mungkin belum tersedia. Mohon bersabar dan nantikan pembaruan selanjutnya."
                ,icon="😊")

elif opsi == "🏛️Budaya & Kuliner":
    st.title("🏛️Budaya & Kuliner")
    st.write("Kenali budaya dan makanan khas dunia.")

elif opsi == "ℹ️Tentang Kami":
    fg.set_url_background("https://media.istockphoto.com/id/1130399708/id/foto/kamera-retro-dengan-pesawat-toy-peta-dan-paspor-di-latar-belakang-putih-konsep-tips-perjalanan.jpg?s=1024x1024&w=is&k=20&c=3gDYdabY4-GrzvK6udmyQNEQFpcJah5ZKY_uTikRZbE=")
    st.set_page_config(
        page_title="Tentang Kelompok Kami - Jelajah Nusantara",
        page_icon="🧭",
        layout="wide"
    )

    # --- HEADER SECTION ---
    st.title("🧭 Tentang Kelompok Kami")
    st.subheader("Mengenal lebih tentang wisata dunia terbaik berbagai negara.")
    st.divider()

    # --- 1. LATAR BELAKANG & VISI ---
    col_visi_text, col_visi_card = st.columns([2, 1], gap="large")

    with col_visi_text:
        st.header("Latar Belakang & Visi")
        st.write(
            """
            Website ini lahir dari kecintaan kami terhadap kekayaan alam dan wisata globalisasi budaya
            yang sering kali luput dari sorotan peta wisata arus utama. Banyak destinasi 
            tersembunyi memiliki pesona luar biasa, namun minim informasi akses dan panduan 
            yang jelas bagi wisatawan yang ingin mengunjungi.
            """
        )
        st.write(
            """
            **Visi kami** adalah menjadi jembatan informasi yang memudahkan siapa saja untuk 
            merencanakan perjalanan secara lebih terarah, bermakna, dan tetap menghargai 
            kelestarian lingkungan maupun kearifan masyarakat setempat.
            """
        )

    with col_visi_card:
        with st.container(border=True):
            st.markdown("Fokus Utama")
            st.metric(label="Destinasi Terkurasi", value="10 Lokasi")
            st.caption("Data diperbarui secara berkala berdasarkan ulasan langsung.")

    st.write("")  # Spasi vertikal

    # --- 2. MISI UTAMA ---
    st.header("Misi Utama Kami")
    m1, m2, m3 = st.columns(3, gap="medium")

    with m1:
        with st.container(border=True):
            st.markdown("#### 📝 Informasi Jujur & Akurat")
            st.write(
                "Menyajikan panduan rute, estimasi biaya, dan kondisi lapangan apa adanya "
                "tanpa dilebih-lebihkan agar wisatawan siap sebelum berangkat."
            )

    with m2:    
        with st.container(border=True):
            st.markdown("#### 🎯 Kurasi Tempat Berkualitas")
            st.write(
                "Memilih destinasi, kuliner lokal, dan penginapan yang benar-benar layak "
                "dikunjungi berdasarkan pengalaman nyata dan keunikan budaya."
            )

    with m3:
        with st.container(border=True):
            st.markdown("🌱 Pariwisata Berkelanjutan")
            st.write(
                "Mendorong wisatawan untuk menjaga kebersihan, mengurangi jejak sampah, "
                "serta mendukung pelaku UMKM dan pemandu lokal."
            )

    st.divider()

    # --- 3. SIAPA DI BALIK LAYAR ---
    st.header("Siapa di Balik Layar?")
    st.write(
    "Proyek ini dikembangkan sebagai bagian dari eksplorasi pengembangan web dan "
    "kurasi konten digital untuk menghadirkan direktori wisata yang ringan dan mudah diakses."
    )

    tim1, tim2, tim3, tim4 = st.columns(4, gap="medium")

    with tim1:
        with st.container(border=True):
            st.markdown("👨‍💻 r")
            st.caption("Home")
            st.write(
                "Mengumpulkan catatan perjalanan, memverifikasi rute transportasi, "
                "dan mendokumentasikan cerita dari warga lokal di setiap destinasi."
            )

    with tim2:
        with st.container(border=True):
            st.markdown("👨‍💻 Muhammad Nazmi Abdallah")
            st.caption("Mengerjakan Tentang Destinasi & Wisata")
            st.write(
                "Yang saya kerjkan ialah ada berbagai isi tentang misi kami salah satu contohnya "
                "misi kami terhadap website wisata dunia"
            )

    with tim3:
        with st.container(border=True):
            st.markdown("👨‍💻 Darma Taruna Heriadi")
            st.caption("Mengerjakan Tentang budaya & Kuliner")
            st.write(
                "Mengumpulkan catatan perjalanan, memverifikasi rute transportasi, "
                "dan mendokumentasikan cerita dari warga lokal di setiap destinasi."
            )

    with tim4:
        with st.container(border=True):
            st.markdown("👨‍💻 Farel Muhammad Hafish")
            st.caption("Mengerjakan bagian Tentang Kami")
            st.write(
                "Yang saya kerjkan ialah ada berbagai isi tentang kami salah satu contohnya " \
                "visi kami terhadap website wisata dunia")

    ""

    # --- BAGIAN KIRIM SARAN DI TENGAH ---
    col_tengah = st.columns([1, 2, 1])

    with col_tengah:
        st.subheader("Kirim Saran Destinasi/Pesan")

        with st.container():
            with st.form("form_kolaborasi", clear_on_submit=True):
                nama = st.text_input("Nama Lengkap", placeholder="Masukkan nama kamu")
                email = st.text_input("Alamat Email", placeholder="nama@email.com")
                topik = st.selectbox(
                    "Tujuan Pesan",
                    [
                        "Rekomendasi Tempat Wisata",
                        "Kolaborasi & Kerja Sama",
                        "Koreksi Informasi Destinasi",
                        "Lainnya",
                    ],
                )
                pesan = st.text_area(
                    "Detail Pesan atau Rekomendasi",
                    placeholder="Ceritakan nama tempat, lokasi, dan daya tariknya...",
                    height=120,
                )

                submitted = st.form_submit_button(
                    "Kirim Pesan", type="primary", use_container_width=True
                )

                if submitted:
                    if nama.strip() and pesan.strip():
                        st.success(f"Terima kasih, {nama}! Pesan atau rekomendasi kamu sudah kami terima.")
                    else:
                        st.warning("Mohon isi minimal Nama Lengkap dan Detail Pesan terlebih dahulu.")