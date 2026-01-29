import streamlit as st
import nltk
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

# --- SETUP & CONFIG ---
st.set_page_config(
    page_title="AI News Summarizer",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="auto"
)

# NLTK Downlaod
packages = ['punkt', 'punkt_tab']
for package in packages:
    try:
        nltk.data.find(f'tokenizers/{package}')
    except LookupError:
        nltk.download(package, quiet=True)

# --- STYLE ---
st.markdown("""
<style>
    .stTextArea textarea {
        font-size: 16px !important;
    }
    .stButton button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.title(" AI News Summarizer")
st.caption("Project Re-Make Skripsi: Implementasi Algoritma TextRank")
st.markdown("---")

# --- SIDEBAR ---
with st.sidebar:
    st.header("Konfigurasi")
    st.info("Aplikasi ini menggunakan metode **Ekstraktif**. AI akan memilih kalimat paling penting tanpa mengubah isinya.")
    sentence_count = st.slider("Jumlah Kalimat Ringkasan:", 1, 10, 3)


# --- MAIN FUNCTION ---
def process_summary(text, sentences_count):
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = TextRankSummarizer()
    summary = summarizer(parser.document, sentences_count)
    
    result = []
    for sentence in summary:
        result.append(str(sentence))
    return " ".join(result)

# --- UI INPUT ---
col1, col2 = st.columns([3, 1])

judul_berita = st.text_input("Judul Berita (Opsional)", placeholder="Tempel judul di sini...")
isi_berita = st.text_area("Isi Berita", height=250, placeholder="Tempel artikel lengkap di sini...")

# --- ACTION ---
if st.button("Ringkas"):
    if isi_berita:
        with st.spinner('Sedang menganalisis grafik kalimat...'):
            try:
                hasil = process_summary(isi_berita, sentence_count)
                
                # TAMPILAN HASIL
                st.success("Analisis Selesai!")
                
                # CONTAINER HASIL
                with st.container():
                    st.markdown("### Hasil Ringkasan")
                    if judul_berita:
                        st.markdown(f"**{judul_berita}**")
                    
                    st.text_area(
                        label="", 
                        value=hasil, 
                        height=250 
                    )
                    
                    # INFO KECIL-KECILAN
                    word_count_asli = len(isi_berita.split())
                    word_count_hasil = len(hasil.split())
                    penghematan = round(((word_count_asli - word_count_hasil) / word_count_asli) * 100)
                    
                    st.caption(f"Statistik: Dari {word_count_asli} kata diringkas menjadi {word_count_hasil} kata. (Hemat waktu baca ~{penghematan}%)")

            except Exception as e:
                st.error(f"Terjadi kesalahan sistem: {e}")
    else:
        st.warning("Mohon masukkan teks berita terlebih dahulu!")

# --- EDUCATIONAL SECTION ---
with st.expander("Gimana sih cara kerjanya? (Penjelasan Singkat)"):
    st.markdown("""
    **Algoritma TextRank** bekerja mirip dengan Algoritma Google PageRank:
    1.  **Tokenisasi:** Memecah paragraf menjadi kalimat-kalimat terpisah.
    2.  **Vektorisasi:** Menghitung kemiripan antar kalimat berdasarkan kata kunci yang sama.
    3.  **Graph Ranking:** Kalimat dianggap sebagai 'Node'. Jika Kalimat A mirip dengan banyak kalimat lain, ia mendapat skor tinggi (Kalimat Penting).
    4.  **Seleksi:** Mengambil kalimat dengan skor tertinggi sesuai jumlah yang diminta user.
    
    *Metode ini dijamin tidak akan ada 'Halusinasi AI' karena murni mengambil kalimat asli.*
    """)