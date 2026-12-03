import streamlit as st
import background as bg

# Konfigurasi dasar halaman
bg.set_url_background("https://media.istockphoto.com/id/1130399708/id/foto/kamera-retro-dengan-pesawat-toy-peta-dan-paspor-di-latar-belakang-putih-konsep-tips-perjalanan.jpg?s=1024x1024&w=is&k=20&c=3gDYdabY4-GrzvK6udmyQNEQFpcJah5ZKY_uTikRZbE=")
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
        st.markdown("###  Fokus Utama")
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
        st.markdown("#### 🌱 Pariwisata Berkelanjutan")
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
        st.markdown("#### 👨‍💻 r")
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
    st.subheader("Kirim Saran Destinasi / Pesan")

    with st.container(border=True):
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