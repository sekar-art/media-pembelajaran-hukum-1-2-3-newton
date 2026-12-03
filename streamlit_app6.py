
import streamlit as st
import textwrap


def render_html(konten, **kwargs):
    """Merender HTML setelah indentasi dibersihkan.

    kwargs diterima agar pemanggilan lama dengan unsafe_allow_html=True
    tetap kompatibel.
    """
    html_bersih = textwrap.dedent(str(konten)).strip()
    # st.html merender HTML langsung sehingga tag tidak dibaca sebagai kode Markdown.
    # Fallback disediakan untuk Streamlit versi lama.
    if hasattr(st, "html"):
        st.html(html_bersih)
    else:
        html_sederhana = "\n".join(
            baris.lstrip() for baris in html_bersih.splitlines()
        )
        st.markdown(html_sederhana, unsafe_allow_html=True)

st.set_page_config(
    page_title="Media Pembelajaran Interaktif",
    page_icon="🔬",
    layout="wide"
)

# ==========================================
# DESAIN TAMPILAN APLIKASI
# ==========================================

render_html("""
<style>
.stApp {
    background: linear-gradient(135deg, #f4f8ff 0%, #eaf2ff 100%);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

h1 {
    color: #142d4e !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #1d426b !important;
    font-weight: 700 !important;
}

h2 {
    margin-top: 1.35rem !important;
}

.page-hero {
    background: linear-gradient(120deg, #142d4e 0%, #1769aa 65%, #278bd1 100%);
    padding: 28px 32px;
    border-radius: 20px;
    color: #ffffff;
    margin: 8px 0 22px 0;
    box-shadow: 0 8px 24px rgba(20, 45, 78, 0.13);
}

.page-hero .eyebrow {
    color: #c8e5ff;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 1.2px;
    margin-bottom: 8px;
}

.page-hero h1 {
    color: #ffffff !important;
    font-size: 2rem !important;
    margin: 0 0 7px 0 !important;
}

.page-hero p {
    color: #e5f2ff !important;
    margin: 0 !important;
    font-size: 1rem;
}

.formula-card {
    background: linear-gradient(135deg, #ffffff, #edf5ff);
    border: 1px solid #cbdff5;
    border-left: 6px solid #278bd1;
    border-radius: 16px;
    padding: 16px 20px;
    margin: 12px 0 20px 0;
}

.formula-label {
    color: #52708f;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

.section-note {
    background: #edf5ff;
    border: 1px solid #d4e5f8;
    border-radius: 12px;
    padding: 12px 16px;
    margin: 8px 0 16px 0;
}

p, li {
    color: #40536b;
    line-height: 1.7;
}

hr {
    border-color: #d6e3f5;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(255,255,255,0.95);
    border: 1px solid #dce8f7;
    border-radius: 16px;
    padding: 12px;
    box-shadow: 0 4px 15px rgba(30,64,110,0.06);
}

.stButton > button {
    background: linear-gradient(90deg, #1769aa, #278bd1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    font-weight: 600;
}

.stButton > button:hover {
    background: #10558f;
    color: white;
    border: none;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #dce8f7;
    padding: 15px;
    border-radius: 14px;
}

[data-testid="stSidebar"] {
    background-color: #e7f0fc;
}

img {
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# INISIALISASI SESSION STATE
# ==========================================

if "halaman" not in st.session_state:
    st.session_state.halaman = "Beranda"

if "catatan_newton" not in st.session_state:
    st.session_state.catatan_newton = {
        "Newton I": [],
        "Newton II": [],
        "Newton III": []
    }

if "status_kuis" not in st.session_state:
    st.session_state.status_kuis = {}


# ==========================================
# BANK SOAL
# ==========================================

BANK_SOAL = {
    "newton1": [
        {
            "pertanyaan": "1. Apa yang dimaksud dengan kelembaman suatu benda?",
            "opsi": [
                "Kecenderungan benda mempertahankan keadaan geraknya",
                "Kemampuan benda menghasilkan gaya dorong",
                "Perubahan kecepatan benda tiap detik",
                "Hubungan antara massa dan percepatan"
            ],
            "jawaban": "Kecenderungan benda mempertahankan keadaan geraknya",
            "pembahasan": "Kelembaman adalah kecenderungan benda mempertahankan keadaan diam atau gerak lurus beraturan ketika resultan gaya nol."
        },
        {
            "pertanyaan": "2. Sebuah buku berada di atas meja dan tidak bergerak. Berapakah resultan gayanya?",
            "opsi": [
                "0 N",
                "Sama dengan gaya beratnya",
                "Sama dengan gaya normalnya",
                "Bergantung luas meja"
            ],
            "jawaban": "0 N",
            "pembahasan": "Buku dalam keadaan setimbang. Gaya berat dan gaya normal saling meniadakan."
        },
        {
            "pertanyaan": "3. Mengapa tubuh penumpang terdorong ke depan saat mobil direm?",
            "opsi": [
                "Tubuh mempertahankan gerak ke depan karena kelembaman",
                "Kursi mendorong penumpang ke depan",
                "Massa penumpang berkurang",
                "Gaya gravitasi menghilang"
            ],
            "jawaban": "Tubuh mempertahankan gerak ke depan karena kelembaman",
            "pembahasan": "Tubuh penumpang cenderung mempertahankan gerak maju meskipun mobil mulai melambat."
        },
        {
            "pertanyaan": "4. Benda bergerak lurus beraturan. Kondisi yang berlaku adalah...",
            "opsi": [
                "Resultan gaya nol dan kecepatan tetap",
                "Resultan gaya positif",
                "Kecepatan selalu bertambah",
                "Tidak ada gravitasi"
            ],
            "jawaban": "Resultan gaya nol dan kecepatan tetap",
            "pembahasan": "Pada gerak lurus beraturan, kecepatan tetap sehingga percepatan dan resultan gaya nol."
        },
        {
            "pertanyaan": "5. Pernyataan yang tepat mengenai Hukum Newton I adalah...",
            "opsi": [
                "Jika resultan gaya nol, benda diam tetap diam atau bergerak lurus beraturan",
                "Resultan gaya sama dengan massa dikali percepatan",
                "Gaya aksi lebih besar dari reaksi",
                "Benda bergerak pasti berhenti sendiri"
            ],
            "jawaban": "Jika resultan gaya nol, benda diam tetap diam atau bergerak lurus beraturan",
            "pembahasan": "Hukum Newton I menyatakan benda mempertahankan keadaan geraknya ketika resultan gaya nol."
        }
    ],

    "newton2": [
        {
            "pertanyaan": "1. Persamaan matematis Hukum Newton II adalah...",
            "opsi": [
                "Resultan gaya = massa x percepatan",
                "Resultan gaya = 0",
                "Gaya aksi = gaya reaksi",
                "Percepatan = massa / gaya"
            ],
            "jawaban": "Resultan gaya = massa x percepatan",
            "pembahasan": "Hukum Newton II dirumuskan dengan ΣF = m × a."
        },
        {
            "pertanyaan": "2. Benda bermassa 4 kg ditarik dengan gaya 12 N. Berapa percepatannya?",
            "opsi": [
                "3 m/s²",
                "48 m/s²",
                "0,33 m/s²",
                "8 m/s²"
            ],
            "jawaban": "3 m/s²",
            "pembahasan": "a = F/m = 12/4 = 3 m/s²."
        },
        {
            "pertanyaan": "3. Jika gaya menjadi dua kali lipat dan massa tetap, percepatan akan...",
            "opsi": [
                "Menjadi dua kali lipat",
                "Menjadi setengahnya",
                "Tetap sama",
                "Menjadi empat kali lipat"
            ],
            "jawaban": "Menjadi dua kali lipat",
            "pembahasan": "Pada massa tetap, percepatan berbanding lurus dengan resultan gaya."
        },
        {
            "pertanyaan": "4. Dua benda diberi gaya sama. Massa A 2 kg dan B 6 kg. Mana yang percepatannya lebih besar?",
            "opsi": [
                "Benda A",
                "Benda B",
                "Keduanya sama",
                "Tidak dapat ditentukan"
            ],
            "jawaban": "Benda A",
            "pembahasan": "Untuk gaya yang sama, benda dengan massa lebih kecil memiliki percepatan lebih besar."
        },
        {
            "pertanyaan": "5. Benda bermassa 5 kg mengalami percepatan 4 m/s². Berapa resultan gayanya?",
            "opsi": [
                "20 N",
                "0,8 N",
                "9 N",
                "1,25 N"
            ],
            "jawaban": "20 N",
            "pembahasan": "F = m × a = 5 × 4 = 20 N."
        }
    ],

    "newton3": [
        {
            "pertanyaan": "1. Bunyi inti Hukum Newton III adalah...",
            "opsi": [
                "Setiap aksi menimbulkan reaksi sama besar dan berlawanan arah",
                "Resultan gaya selalu nol",
                "Percepatan berbanding terbalik dengan massa",
                "Benda mempertahankan keadaannya"
            ],
            "jawaban": "Setiap aksi menimbulkan reaksi sama besar dan berlawanan arah",
            "pembahasan": "Hukum Newton III menjelaskan pasangan gaya interaksi yang besarnya sama dan arahnya berlawanan."
        },
        {
            "pertanyaan": "2. Mengapa gaya aksi dan reaksi tidak saling meniadakan?",
            "opsi": [
                "Karena bekerja pada dua benda berbeda",
                "Karena besar gayanya berbeda",
                "Karena arahnya sama",
                "Karena hanya muncul saat diam"
            ],
            "jawaban": "Karena bekerja pada dua benda berbeda",
            "pembahasan": "Aksi dan reaksi bekerja pada dua benda yang berlainan."
        },
        {
            "pertanyaan": "3. Gas roket disemburkan ke bawah dengan gaya 500 N. Gaya reaksi pada roket adalah...",
            "opsi": [
                "500 N ke atas",
                "500 N ke bawah",
                "250 N ke atas",
                "0 N"
            ],
            "jawaban": "500 N ke atas",
            "pembahasan": "Gaya reaksi sama besar dan berlawanan arah dengan gaya aksi."
        },
        {
            "pertanyaan": "4. Pasangan aksi-reaksi saat seseorang berjalan adalah...",
            "opsi": [
                "Kaki mendorong lantai ke belakang; lantai mendorong kaki ke depan",
                "Berat orang dan gaya normal",
                "Gaya gravitasi dan gaya dorong",
                "Gaya gesek udara dan berat"
            ],
            "jawaban": "Kaki mendorong lantai ke belakang; lantai mendorong kaki ke depan",
            "pembahasan": "Kaki mendorong lantai, kemudian lantai memberikan gaya berlawanan pada kaki."
        },
        {
            "pertanyaan": "5. Benda A menekan benda B ke kanan sebesar 15 N. Gaya B pada A adalah...",
            "opsi": [
                "15 N ke kiri",
                "15 N ke kanan",
                "30 N ke kiri",
                "0 N"
            ],
            "jawaban": "15 N ke kiri",
            "pembahasan": "Gaya reaksi memiliki besar sama dengan aksi dan arah berlawanan."
        }
    ]
}


# ==========================================
# FUNGSI NAVIGASI
# ==========================================

def tombol_kembali():
    if st.button("⬅️ Kembali ke Beranda"):
        st.session_state.halaman = "Beranda"
        st.rerun()


def header_materi(judul, subjudul, pengantar, ikon):
    """Header halaman materi dengan gaya yang konsisten dengan beranda."""
    render_html(
        f"""
        <div class="page-hero">
            <div class="eyebrow">{ikon}  MEDIA PEMBELAJARAN FISIKA</div>
            <h1>{judul}</h1>
            <p>{subjudul}</p>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(pengantar)


def kartu_rumus(label, rumus, keterangan):
    """Menampilkan rumus utama dalam kartu khusus."""
    render_html(
        f'<div class="formula-card"><div class="formula-label">{label}</div>'
        f'<div style="color:#40536b;">{keterangan}</div></div>',
        unsafe_allow_html=True
    )
    with st.container(border=True):
        st.latex(rumus)


# ==========================================
# FUNGSI KUIS
# ==========================================

def tampilkan_kuis(judul, daftar_soal, key_prefix):
    st.subheader(judul)

    st.caption(
        f"Terdapat {len(daftar_soal)} soal. "
        "Pilih jawaban kemudian klik Cek Jawaban."
    )

    jumlah_benar = 0
    jumlah_diperiksa = 0

    for idx, item in enumerate(daftar_soal):
        item_key = f"{key_prefix}_soal_{idx}"

        with st.container(border=True):
            pilihan = st.radio(
                item["pertanyaan"],
                item["opsi"],
                key=f"radio_{item_key}"
            )

            if st.button(
                "Cek Jawaban",
                key=f"btn_{item_key}"
            ):
                st.session_state.status_kuis[item_key] = pilihan

            if item_key in st.session_state.status_kuis:
                jumlah_diperiksa += 1

                jawaban = st.session_state.status_kuis[item_key]

                if jawaban == item["jawaban"]:
                    jumlah_benar += 1
                    st.success(
                        f"Benar! {item['pembahasan']}"
                    )
                else:
                    st.error(
                        f"Jawaban benar: {item['jawaban']}. "
                        f"{item['pembahasan']}"
                    )

    st.info(
        f"Skor: {jumlah_benar} benar dari "
        f"{jumlah_diperiksa} soal yang sudah diperiksa."
    )


# ==========================================
# FUNGSI REKAP PERCOBAAN
# ==========================================

def tampilkan_rekap_percobaan(nama_halaman, data_baris, key_prefix):

    st.subheader("📋 Catatan Pengamatan Percobaan")

    if st.button(
        "➕ Catat Percobaan",
        key=f"catat_{key_prefix}"
    ):
        nomor = len(
            st.session_state.catatan_newton[nama_halaman]
        ) + 1

        baris = {
            "No": nomor,
            **data_baris
        }

        st.session_state.catatan_newton[nama_halaman].append(
            baris
        )

        st.toast("Percobaan berhasil dicatat.")

    riwayat = st.session_state.catatan_newton[nama_halaman]

    if riwayat:

        st.dataframe(
            riwayat,
            width="stretch",
            hide_index=True
        )

        import pandas as pd

        df = pd.DataFrame(riwayat)

        st.download_button(
            "⬇️ Unduh Rekap CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name=f"rekap_{key_prefix}.csv",
            mime="text/csv"
        )

        if st.button(
            "🗑️ Hapus Catatan",
            key=f"hapus_{key_prefix}"
        ):
            st.session_state.catatan_newton[nama_halaman] = []
            st.rerun()

    else:
        st.info("Belum ada percobaan yang dicatat.")


# ==========================================
# HALAMAN BERANDA
# ==========================================

if st.session_state.halaman == "Beranda":

    render_html("""
    <div style="
        background: linear-gradient(120deg, #142d4e, #1769aa);
        padding: 38px;
        border-radius: 20px;
        color: white;
        margin-bottom: 25px;
    ">
        <div style="font-size:15px;color:#c8e5ff;">
            MEDIA PEMBELAJARAN FISIKA INTERAKTIF
        </div>

        <h1 style="color:white !important;font-size:35px;">
            MEDIA PEMBELAJARAN FISIKA
        </h1>

        <p style="color:#e5f2ff;font-size:17px;">
            Kenali gaya dan gerak benda melalui materi,
            ilustrasi, simulasi interaktif, dan kuis.
        </p>

        <div style="
            display:inline-block;
            background:rgba(255,255,255,0.15);
            padding:8px 15px;
            border-radius:20px;
            color:white;
        ">
            ✦ Materi Hukum Newton I, II, dan III
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📚 Pilih Materi Pembelajaran")

    st.write(
        "Silakan pilih salah satu materi Hukum Newton "
        "untuk mulai belajar dan mencoba simulasi."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.markdown("## ⚖️")
            st.subheader("Hukum Newton I")
            st.caption("Hukum Kelembaman")
            st.write(
                "Pelajari kecenderungan benda mempertahankan "
                "keadaan diam atau geraknya."
            )
            st.latex(r"\sum F = 0")

            if st.button(
                "Mulai Belajar →",
                key="menu_newton1",
                use_container_width=True
            ):
                st.session_state.halaman = "Newton I"
                st.rerun()

    with col2:
        with st.container(border=True):
            st.markdown("## 🚀")
            st.subheader("Hukum Newton II")
            st.caption("Gaya dan Percepatan")
            st.write(
                "Pelajari hubungan antara resultan gaya, "
                "massa, dan percepatan benda."
            )
            st.latex(r"\sum F = ma")

            if st.button(
                "Mulai Belajar →",
                key="menu_newton2",
                use_container_width=True
            ):
                st.session_state.halaman = "Newton II"
                st.rerun()

    with col3:
        with st.container(border=True):
            st.markdown("## 🤝")
            st.subheader("Hukum Newton III")
            st.caption("Aksi dan Reaksi")
            st.write(
                "Pelajari pasangan gaya aksi dan reaksi "
                "yang bekerja pada dua benda berbeda."
            )
            st.latex(
                r"\vec F_{aksi}=-\vec F_{reaksi}"
            )

            if st.button(
                "Mulai Belajar →",
                key="menu_newton3",
                use_container_width=True
            ):
                st.session_state.halaman = "Newton III"
                st.rerun()

    st.write("")
    st.subheader("📘 Panduan Penggunaan")
    st.write("Belum pernah menggunakan media ini? Buka panduan untuk melihat langkah-langkah penggunaannya.")
    if st.button("Lihat Panduan Penggunaan →", key="buka_panduan", use_container_width=True):
        st.session_state.halaman = "Panduan Penggunaan"
        st.rerun()

    st.subheader("✨ Fitur Pembelajaran")

    f1, f2, f3 = st.columns(3)

    with f1:
        with st.container(border=True):
            st.markdown("### 📖 Materi")
            st.write("Penjelasan konsep dan rumus Hukum Newton.")

    with f2:
        with st.container(border=True):
            st.markdown("### 🧪 Simulasi")
            st.write("Ubah variabel dan amati hasil percobaan.")

    with f3:
        with st.container(border=True):
            st.markdown("### 📝 Kuis")
            st.write("Uji pemahaman melalui soal dan pembahasan.")

    st.divider()

    st.caption(
        "FISIKA | "
        "Media Pembelajaran Interaktif Hukum Newton I, II, dan III"
    )


# ==========================================
# HALAMAN PANDUAN PENGGUNAAN
# ==========================================

elif st.session_state.halaman == "Panduan Penggunaan":

    tombol_kembali()
    header_materi(
        "PANDUAN PENGGUNAAN",
        "Langkah-langkah menggunakan media pembelajaran",
        "Ikuti panduan berikut agar kamu dapat mempelajari materi, mencoba simulasi, mencatat hasil, dan mengerjakan kuis dengan mudah.",
        "📘"
    )

    st.subheader("Alur penggunaan media")
    st.caption("Gunakan langkah-langkah berikut secara berurutan.")

    langkah = [
        ("01", "Buka aplikasi", "Akses media pembelajaran melalui browser pada laptop atau perangkat yang terhubung ke internet. Pada halaman beranda, baca pengantar singkat dan pilih materi yang ingin dipelajari."),
        ("02", "Pilih materi Hukum Newton", "Pilih salah satu menu Hukum Newton I, II, atau III. Mulailah dari Hukum Newton I jika ingin mempelajari materi secara berurutan."),
        ("03", "Pelajari materi dan ilustrasi", "Baca penjelasan konsep, perhatikan rumus, dan amati ilustrasi serta contoh penerapan dalam kehidupan sehari-hari. Pahami terlebih dahulu besaran fisika yang dibahas."),
        ("04", "Coba simulasi interaktif", "Atur variabel yang tersedia menggunakan pilihan atau slider. Misalnya, pada Hukum Newton II ubah resultan gaya dan massa benda. Amati perubahan nilai percepatan dan keterangan yang ditampilkan."),
        ("05", "Catat dan amati hasil simulasi", "Setelah mencoba suatu pengaturan, pilih tombol Catat Percobaan untuk menyimpan hasilnya. Bandingkan beberapa hasil percobaan. Jika diperlukan, unduh catatan dalam format CSV."),
        ("06", "Kerjakan kuis", "Pilih jawaban pada setiap soal, kemudian tekan tombol Cek Jawaban. Baca nilai sementara dan pembahasan yang muncul untuk mengetahui alasan jawaban benar atau perlu diperbaiki.")
    ]

    for nomor, judul_langkah, uraian in langkah:
        with st.container(border=True):
            kolom_nomor, kolom_isi = st.columns([1, 8])
            with kolom_nomor:
                st.markdown(f"### {nomor}")
            with kolom_isi:
                st.markdown(f"**{judul_langkah}**")
                st.write(uraian)

    st.info("Tips belajar: ubah satu variabel dalam satu waktu agar kamu lebih mudah melihat pengaruh variabel tersebut terhadap hasil simulasi.")

    with st.container(border=True):
        st.markdown("**Urutan belajar yang disarankan**")
        st.write("Beranda → Pilih materi → Baca materi → Amati ilustrasi → Coba simulasi → Catat hasil → Kerjakan kuis.")
        if st.button("Mulai Belajar Hukum Newton I →", key="panduan_ke_newton1", use_container_width=True):
            st.session_state.halaman = "Newton I"
            st.rerun()


# ==========================================
# HALAMAN HUKUM NEWTON I
# ==========================================

elif st.session_state.halaman == "Newton I":

    tombol_kembali()

    header_materi(
        "HUKUM NEWTON I",
        "Hukum Kelembaman (Inersia)",
        """
        Hukum Newton I menjelaskan bahwa benda akan tetap diam
        atau bergerak lurus beraturan apabila resultan gaya
        yang bekerja padanya sama dengan nol. Kecenderungan
        mempertahankan keadaan gerak ini disebut kelembaman.
        """,
        "⚖️"
    )

    kartu_rumus(
        "Rumus utama Hukum Newton I",
        r"\sum F = 0",
        "Resultan seluruh gaya yang bekerja pada benda sama dengan nol."
    )

    st.divider()

    st.header("Penjelasan Materi")

    st.write("""
    Hukum Newton I disebut juga hukum kelembaman.

    Artinya:

    - **Benda diam** akan tetap diam.
    - **Benda bergerak** akan tetap bergerak lurus dengan kecepatan tetap.
    """)

    st.info(
        "💡 Resultan gaya sama dengan nol bukan berarti "
        "tidak ada gaya sama sekali, melainkan gaya-gaya "
        "yang bekerja saling meniadakan."
    )

    st.header("Contoh dalam Kehidupan Sehari-hari")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1449965408869-eaa3f722e40a?w=600",
            caption="Ilustrasi berkendara di jalan raya",
            width="stretch"
        )

    with col2:
        st.write("**Penumpang di dalam kendaraan**")
        st.write("""
        Ketika kendaraan yang sedang melaju tiba-tiba direm,
        tubuh penumpang cenderung terdorong ke depan.

        Hal ini terjadi karena tubuh penumpang berusaha
        mempertahankan keadaan geraknya yang semula.
        """)

    st.header("3. Ilustrasi Hukum Newton I")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Benda Diam")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:60px;'>📦</div>"
                "<b>Benda tetap diam (v = 0)</b></div>",
                unsafe_allow_html=True
            )
            st.caption("Resultan gaya = 0 N")

    with col2:
        with st.container(border=True):
            st.subheader("Benda Bergerak")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:60px;'>📦 ➡️</div>"
                "<b>Kecepatan tetap</b></div>",
                unsafe_allow_html=True
            )
            st.caption("Resultan gaya = 0 N")

    st.header("4. Simulasi Interaktif Kelembaman")
    render_html("<div class=\"section-note\">Atur keadaan awal dan resultan gaya, lalu amati perubahan kondisi gerak benda.</div>", unsafe_allow_html=True)

    st.write(
        "Pilih keadaan awal benda dan atur resultan gaya."
    )

    c1, c2 = st.columns(2)

    with c1:
        keadaan = st.selectbox(
            "Keadaan awal benda:",
            ["Diam", "Bergerak dengan kecepatan tetap"],
            key="n1_keadaan"
        )

    with c2:
        gaya = st.slider(
            "Resultan gaya (N):",
            -20, 20, 0, 2,
            key="n1_gaya"
        )

    st.metric("Resultan Gaya", f"{gaya} N")

    if gaya == 0:

        if keadaan == "Diam":
            status = "BENDA TETAP DIAM"
            posisi = 50
        else:
            status = "GERAK LURUS BERATURAN"
            posisi = 65

        st.success(
            "Resultan gaya nol. " + status
        )

    elif gaya > 0:
        status = "DIPERCEPAT KE KANAN"
        posisi = min(85, 50 + gaya * 1.5)

        st.warning(
            "Benda mengalami percepatan ke kanan."
        )

    else:
        status = "DIPERCEPAT KE KIRI"
        posisi = max(15, 50 + gaya * 1.5)

        st.warning(
            "Benda mengalami percepatan ke kiri."
        )

    render_html(
        f"""
        <div style="
            background:#ffffff;
            border:2px solid #c5dcf3;
            border-radius:12px;
            padding:20px;
            margin:15px 0;
        ">
            <div style="text-align:center;font-weight:bold;">
                {status}
            </div>

            <div style="
                position:relative;
                height:75px;
                border-bottom:4px solid #555;
            ">
                <div style="
                    position:absolute;
                    left:{posisi}%;
                    top:10px;
                    transform:translateX(-50%);
                    font-size:35px;
                ">
                    📦
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    tampilkan_rekap_percobaan(
        "Newton I",
        {
            "Keadaan Awal": keadaan,
            "Resultan Gaya (N)": gaya,
            "Kondisi Gerak": status
        },
        "newton1"
    )

    st.divider()

    st.header("5. Kuis Pemahaman")

    tampilkan_kuis(
        "Mari uji pemahaman Hukum Newton I!",
        BANK_SOAL["newton1"],
        "newton1"
    )


# ==========================================
# HALAMAN HUKUM NEWTON II
# ==========================================

elif st.session_state.halaman == "Newton II":

    tombol_kembali()

    header_materi(
        "HUKUM NEWTON II",
        "Hubungan Gaya, Massa, dan Percepatan",
        """
        Hukum Newton II menjelaskan bahwa percepatan benda
        dipengaruhi oleh resultan gaya dan massa. Semakin besar
        resultan gaya, semakin besar percepatannya untuk massa
        tetap. Sebaliknya, massa yang lebih besar menghasilkan
        percepatan lebih kecil jika gayanya tetap.
        """,
        "🚀"
    )

    kartu_rumus(
        "Rumus utama Hukum Newton II",
        r"\sum F = ma \quad \Longleftrightarrow \quad "
        r"a = \frac{\sum F}{m}",
        "Percepatan merupakan hasil pembagian resultan gaya dengan massa benda."
    )

    st.divider()

    st.header("1. Materi Singkat")

    st.write("""
    Ketika resultan gaya pada benda tidak sama dengan nol,
    benda mengalami percepatan.

    - Jika gaya diperbesar dan massa tetap, percepatan meningkat.
    - Jika massa diperbesar dan gaya tetap, percepatan mengecil.
    """)

    st.info(
        "💡 Benda bermassa besar lebih sulit dipercepat "
        "untuk gaya yang sama."
    )

    st.header("2. Contoh dalam Kehidupan Sehari-hari")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?w=600",
            caption="Ilustrasi barang di gudang",
            width="stretch"
        )

    with col2:
        st.write("**Troli kosong dan troli penuh**")
        st.write("""
        Mendorong troli kosong lebih mudah dipercepat
        dibandingkan troli yang penuh muatan dengan gaya sama.

        Semakin besar massa troli, semakin kecil percepatannya.
        """)

    st.header("3. Ilustrasi Hukum Newton II")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Gaya Besar")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:50px;'>➡️➡️ 📦</div>"
                "<b>Percepatan lebih besar</b></div>",
                unsafe_allow_html=True
            )

    with col2:
        with st.container(border=True):
            st.subheader("Massa Besar")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:50px;'>➡️ 🏋️</div>"
                "<b>Percepatan lebih kecil</b></div>",
                unsafe_allow_html=True
            )

    st.header("4. Simulasi Interaktif")
    render_html("<div class=\"section-note\">Ubah nilai gaya dan massa untuk melihat pengaruhnya terhadap percepatan benda.</div>", unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        gaya_n2 = st.slider(
            "Resultan gaya (N):",
            -40, 40, 10, 2,
            key="n2_gaya"
        )

    with c2:
        massa_n2 = st.slider(
            "Massa benda (kg):",
            1, 20, 5, 1,
            key="n2_massa"
        )

    percepatan_n2 = gaya_n2 / massa_n2

    m1, m2, m3 = st.columns(3)

    m1.metric("Gaya", f"{gaya_n2} N")
    m2.metric("Massa", f"{massa_n2} kg")
    m3.metric("Percepatan", f"{percepatan_n2:.2f} m/s²")

    if percepatan_n2 > 0:
        status = "DIPERCEPAT KE KANAN"
    elif percepatan_n2 < 0:
        status = "DIPERCEPAT KE KIRI"
    else:
        status = "TIDAK MENGALAMI PERCEPATAN"

    render_html(
        f"""
        <div style="
            background:#ffffff;
            border:2px solid #c5dcf3;
            border-radius:12px;
            padding:20px;
            text-align:center;
            margin:15px 0;
        ">
            <div style="font-size:45px;">📦</div>
            <b>{status}</b>
            <p>Percepatan: {percepatan_n2:.2f} m/s²</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        f"**Perhitungan:** "
        f"a = F/m = {gaya_n2}/{massa_n2} "
        f"= {percepatan_n2:.2f} m/s²"
    )

    tampilkan_rekap_percobaan(
        "Newton II",
        {
            "Resultan Gaya (N)": gaya_n2,
            "Massa (kg)": massa_n2,
            "Percepatan (m/s²)": round(percepatan_n2, 2),
            "Status": status
        },
        "newton2"
    )

    st.divider()

    st.header("5. Kuis Pemahaman")

    tampilkan_kuis(
        "Mari uji pemahaman Hukum Newton II!",
        BANK_SOAL["newton2"],
        "newton2"
    )


# ==========================================
# HALAMAN HUKUM NEWTON III
# ==========================================

elif st.session_state.halaman == "Newton III":

    tombol_kembali()

    header_materi(
        "HUKUM NEWTON III",
        "Hukum Aksi dan Reaksi",
        """
        Hukum Newton III menyatakan bahwa setiap interaksi
        antara dua benda melibatkan pasangan gaya. Kedua gaya
        memiliki besar yang sama, arah berlawanan, dan bekerja
        pada dua benda yang berbeda.
        """,
        "🤝"
    )

    kartu_rumus(
        "Rumus utama Hukum Newton III",
        r"\vec F_{aksi} = -\vec F_{reaksi}",
        "Gaya aksi dan reaksi sama besar, berlawanan arah, dan bekerja pada benda berbeda."
    )

    st.divider()

    st.header("1. Materi Singkat")

    st.write("""
    Gaya aksi dan reaksi selalu muncul berpasangan
    pada dua benda yang berbeda.

    - Besar gaya aksi dan reaksi sama.
    - Arah kedua gaya berlawanan.
    - Kedua gaya bekerja pada benda berbeda.
    """)

    st.info(
        "💡 Gaya aksi dan reaksi tidak saling meniadakan "
        "karena bekerja pada benda yang berbeda."
    )

    st.header("2. Contoh dalam Kehidupan Sehari-hari")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1517976487492-5750f3195933?w=600",
            caption="Ilustrasi peluncuran roket",
            width="stretch"
        )

    with col2:
        st.write("**Peluncuran roket dan berenang**")
        st.write("""
        Roket menyemburkan gas ke bawah sehingga gas
        memberikan gaya reaksi yang mendorong roket ke atas.

        Saat berenang, perenang mendorong air ke belakang
        dan air mendorong tubuh perenang ke depan.
        """)

    st.header("3. Ilustrasi Hukum Newton III")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Gaya Aksi")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:50px;'>🟦 ➡️</div>"
                "<b>Gaya ke kanan</b></div>",
                unsafe_allow_html=True
            )

    with col2:
        with st.container(border=True):
            st.subheader("Gaya Reaksi")
            render_html(
                "<div style='background:#e8f1fa;padding:30px;"
                "border-radius:12px;text-align:center;'>"
                "<div style='font-size:50px;'>⬅️ 🟥</div>"
                "<b>Gaya ke kiri</b></div>",
                unsafe_allow_html=True
            )

    st.header("4. Simulasi Interaktif Aksi-Reaksi")
    render_html("<div class=\"section-note\">Geser nilai gaya aksi. Aplikasi akan menampilkan gaya reaksi dengan besar sama dan arah berlawanan.</div>", unsafe_allow_html=True)

    gaya_aksi = st.slider(
        "Atur besar gaya aksi (N):",
        0, 50, 20, 5,
        key="n3_aksi"
    )

    gaya_reaksi = -gaya_aksi

    r1, r2 = st.columns(2)

    r1.metric(
        "Gaya Aksi",
        f"+{gaya_aksi} N (Ke kanan)"
    )

    r2.metric(
        "Gaya Reaksi",
        f"{gaya_reaksi} N (Ke kiri)"
    )

    render_html(
        f"""
        <div style="
            background:#ffffff;
            border:2px solid #c5dcf3;
            border-radius:12px;
            padding:25px;
            margin:15px 0;
        ">
            <div style="display:flex;justify-content:space-around;
                        align-items:center;text-align:center;">
                <div>
                    <div style="font-size:40px;">🟦</div>
                    <b>Benda A</b>
                    <p>⬅️ {gaya_reaksi} N</p>
                </div>

                <div style="font-size:35px;">⇄</div>

                <div>
                    <div style="font-size:40px;">🟥</div>
                    <b>Benda B</b>
                    <p>{gaya_aksi} N ➡️</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    if gaya_aksi == 0:
        st.info("Besar gaya interaksi adalah 0 N.")
    else:
        st.success(
            f"Benda A memberikan gaya {gaya_aksi} N ke kanan "
            f"pada Benda B. Benda B memberikan gaya "
            f"{gaya_aksi} N ke kiri pada Benda A."
        )

    tampilkan_rekap_percobaan(
        "Newton III",
        {
            "Gaya Aksi (N)": gaya_aksi,
            "Gaya Reaksi (N)": gaya_reaksi,
            "Arah Reaksi": "Ke kiri" if gaya_aksi > 0 else "Tidak ada gaya"
        },
        "newton3"
    )

    st.divider()

    st.header("5. Kuis Pemahaman")

    tampilkan_kuis(
        "Mari uji pemahaman Hukum Newton III!",
        BANK_SOAL["newton3"],
        "newton3"
    )