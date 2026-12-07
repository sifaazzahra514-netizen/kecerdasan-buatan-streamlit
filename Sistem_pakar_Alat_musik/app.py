import streamlit as st
import pandas as pd
from pathlib import Path
import re
from urllib.parse import quote_plus

# ============================================================
# 1. KONFIGURASI APLIKASI
# ============================================================

st.set_page_config(
    page_title="Belajar Budaya Nusantara • Alat Musik Tradisional",
    page_icon="🎼",
    layout="wide",
    initial_sidebar_state="expanded",
)

FOLDER = Path(__file__).resolve().parent

# ============================================================
# 2. DESAIN BLACK & GOLD LUXURY HERITAGE
# ============================================================

LUXURY_GOLD_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg-obsidian: #09090b;
    --bg-charcoal: #121216;
    --gold-primary: #d4af37;
    --gold-light: #f3cf7a;
    --gold-dark: #997422;
    --text-ivory: #f5f2eb;
    --text-muted: #b5afa2;
}

.stApp {
    background:
      radial-gradient(circle at 12% 15%, rgba(212, 175, 55, 0.14), transparent 32%),
      radial-gradient(circle at 88% 82%, rgba(184, 134, 11, 0.12), transparent 35%),
      linear-gradient(145deg, #070709 0%, #111115 50%, #0b0a0e 100%);
    color: var(--text-ivory);
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp:before {
    content: "";
    position: fixed;
    inset: 0 0 auto 0;
    height: 4px;
    z-index: 999;
    pointer-events: none;
    background: linear-gradient(90deg, #5c4310, #d4af37, #fce19c, #d4af37, #5c4310);
    box-shadow: 0 2px 15px rgba(212, 175, 55, 0.45);
}

h1, h2, h3 {
    font-family: 'Cinzel', Georgia, serif !important;
    color: #f3cf7a !important;
    letter-spacing: 0.6px;
}

h1 {
    font-size: 2.35rem !important;
    font-weight: 800 !important;
}

h2 {
    border-bottom: 1px solid rgba(212, 175, 55, 0.35);
    padding-bottom: 0.4rem;
    font-size: 1.55rem !important;
}

.stApp p,
.stApp label,
.stApp li {
    color: #f5f2eb;
}

div[data-testid="stVerticalBlockBorderWrapper"],
div[data-testid="stForm"],
div[data-testid="stExpander"] {
    border: 1px solid rgba(212, 175, 55, 0.28) !important;
    border-radius: 16px !important;
    background: linear-gradient(160deg, rgba(26, 25, 31, 0.92), rgba(15, 15, 19, 0.95)) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(243, 207, 122, 0.12);
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #19181e, #101014);
    border: 1px solid rgba(212, 175, 55, 0.32);
    border-left: 4px solid #d4af37;
    padding: 16px 20px;
    border-radius: 14px;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4);
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] * {
    color: #b5afa2 !important;
}

div[data-testid="stMetricValue"] * {
    color: #f3cf7a !important;
}

section[data-testid="stSidebar"] {
    background:
      radial-gradient(circle at 20% 8%, rgba(212, 175, 55, 0.18), transparent 32%),
      linear-gradient(180deg, #060608 0%, #101014 55%, #08080a 100%);
    border-right: 1px solid rgba(212, 175, 55, 0.35);
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #f5f2eb !important;
}

.stButton > button,
.stDownloadButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #e5c168 0%, #c59b32 50%, #9b731c 100%) !important;
    color: #0b0a0d !important;
    border: 1px solid #fce19c !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    padding: 0.62rem 1.2rem !important;
    box-shadow: 0 4px 16px rgba(212, 175, 55, 0.28);
    transition: all 0.25s ease;
}

.stButton > button *,
.stDownloadButton > button *,
.stFormSubmitButton > button * {
    color: #0b0a0d !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {
    transform: translateY(-2px);
    background: linear-gradient(135deg, #f5d787 0%, #d4af37 55%, #b08524 100%) !important;
    box-shadow: 0 8px 24px rgba(212, 175, 55, 0.45);
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    background: #16161c !important;
    border: 1px solid rgba(212, 175, 55, 0.35) !important;
    border-radius: 10px !important;
}

div[data-baseweb="select"] span,
.stTextInput input,
.stTextArea textarea {
    color: #f5f2eb !important;
}

ul[data-baseweb="menu"] {
    background-color: #16161c !important;
    border: 1px solid rgba(212, 175, 55, 0.4) !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(212, 175, 55, 0.35);
    border-radius: 14px;
    overflow: hidden;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-left: 4px solid #d4af37;
    background: rgba(24, 23, 29, 0.9) !important;
}

button[data-baseweb="tab"] {
    color: #b5afa2 !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #f3cf7a !important;
    border-bottom-color: #d4af37 !important;
}

hr {
    border-color: rgba(212, 175, 55, 0.25) !important;
}

.hero-box {
    background: linear-gradient(135deg, rgba(28, 26, 33, 0.95), rgba(14, 14, 18, 0.98));
    border: 1px solid rgba(212, 175, 55, 0.45);
    border-radius: 20px;
    padding: 2rem 2.2rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.6), inset 0 0 40px rgba(212, 175, 55, 0.05);
    position: relative;
    overflow: hidden;
}

.hero-subtitle {
    color: #d4af37 !important;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Cinzel', serif;
    font-size: 2.2rem;
    font-weight: 800;
    color: #f3cf7a !important;
    margin: 0 0 0.6rem 0;
}

.gold-badge {
    display: inline-block;
    padding: 4px 12px;
    margin: 3px 6px 3px 0;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    background: rgba(212, 175, 55, 0.14);
    border: 1px solid rgba(212, 175, 55, 0.45);
    color: #f3cf7a !important;
}

.instrument-card {
    background: linear-gradient(155deg, #19181f 0%, #101014 100%);
    border: 1px solid rgba(212, 175, 55, 0.32);
    border-radius: 16px;
    padding: 1.25rem;
    margin-bottom: 1rem;
    transition: transform 0.2s ease, border-color 0.2s ease;
}

.instrument-card:hover {
    border-color: #f3cf7a;
}

.luxury-footer {
    margin-top: 2.5rem;
    padding: 16px;
    text-align: center;
    color: #d4af37 !important;
    background: linear-gradient(90deg, #09090b, #17161c, #09090b);
    border-top: 1px solid rgba(212, 175, 55, 0.45);
    border-bottom: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 12px;
    letter-spacing: 2px;
    font-size: 0.8rem;
    font-weight: 600;
}
</style>
"""

st.markdown(LUXURY_GOLD_CSS, unsafe_allow_html=True)

# ============================================================
# 3. DATASET
# ============================================================

DATA_PATHS = [
    FOLDER / "dataset_budaya_alatmusik_tradisionall.xlsx",
    FOLDER / "data" / "dataset_budaya_alatmusik_tradisionall.xlsx",
]

SHEET_NAME = "Data_Bersih"

KOLOM_WAJIB = [
    "nama",
    "daerah",
    "bahan",
    "cara",
    "sumber bunyi",
    "bentuk",
    "deskripsi",
    "refrensi",
]

ATRIBUT = {
    "daerah": "Daerah Asal",
    "bahan": "Bahan Alat Musik",
    "cara": "Cara Memainkan",
    "sumber bunyi": "Sumber Bunyi",
    "bentuk": "Bentuk Alat Musik",
}

KOORDINAT_WILAYAH = {
    "aceh": (4.6951, 96.7494),
    "sumatera utara": (2.1154, 99.5451),
    "medan": (3.5952, 98.6722),
    "sumatera barat": (-0.7399, 100.8000),
    "minangkabau": (-0.7399, 100.8000),
    "padang": (-0.9471, 100.4172),
    "riau": (0.2933, 101.7068),
    "kepulauan riau": (3.9457, 108.1429),
    "jambi": (-1.6101, 103.6131),
    "sumatera selatan": (-3.3194, 103.9144),
    "palembang": (-2.9761, 104.7754),
    "bengkulu": (-3.7928, 102.2608),
    "lampung": (-4.5586, 105.4068),
    "bangka belitung": (-2.7411, 106.4406),
    "banten": (-6.4058, 106.0640),
    "dki jakarta": (-6.2088, 106.8456),
    "jakarta": (-6.2088, 106.8456),
    "jawa barat": (-6.9175, 107.6191),
    "bandung": (-6.9175, 107.6191),
    "jawa tengah": (-7.1510, 110.1403),
    "di yogyakarta": (-7.7956, 110.3695),
    "yogyakarta": (-7.7956, 110.3695),
    "jawa timur": (-7.5361, 112.2384),
    "surabaya": (-7.2575, 112.7521),
    "bali": (-8.4095, 115.1889),
    "nusa tenggara barat": (-8.6529, 117.3616),
    "lombok": (-8.6510, 116.3249),
    "nusa tenggara timur": (-8.6574, 121.0794),
    "kalimantan barat": (-0.2788, 111.4753),
    "kalimantan tengah": (-1.6815, 113.3824),
    "kalimantan selatan": (-3.0926, 115.2838),
    "kalimantan timur": (0.5387, 116.4194),
    "kalimantan utara": (3.0731, 116.0414),
    "sulawesi utara": (0.6247, 123.9750),
    "minahasa": (1.2683, 124.8414),
    "gorontalo": (0.6999, 122.4467),
    "sulawesi tengah": (-1.4300, 121.4456),
    "sulawesi barat": (-2.8441, 119.2321),
    "sulawesi selatan": (-3.6688, 119.9740),
    "makassar": (-5.1477, 119.4327),
    "sulawesi tenggara": (-4.1449, 122.1746),
    "maluku": (-3.2385, 130.1453),
    "maluku utara": (1.5709, 127.8088),
    "papua": (-4.2699, 138.0804),
    "papua barat": (-1.3361, 133.1747),
}


@st.cache_data
def load_data(file_path):
    data = pd.read_excel(file_path, sheet_name=SHEET_NAME, engine="openpyxl")
    data.columns = data.columns.astype(str).str.strip().str.lower()

    missing = [col for col in KOLOM_WAJIB if col not in data.columns]
    if missing:
        raise ValueError("Kolom dataset tidak ditemukan: " + ", ".join(missing))

    data = data[KOLOM_WAJIB].copy()
    data = data.dropna(subset=["nama"])

    for col in KOLOM_WAJIB:
        data[col] = data[col].fillna("").astype(str).str.strip()

    # Nama alat musik yang sama dapat memiliki daerah atau varian berbeda.
    # Karena itu, duplikasi diperiksa berdasarkan nama dan daerah.
    data = data[data["nama"] != ""].drop_duplicates(
        subset=["nama", "daerah"],
        keep="first"
    )
    return data.reset_index(drop=True)


DATA_PATH = next((path for path in DATA_PATHS if path.exists()), None)

if DATA_PATH is None:
    st.error(
        "Dataset Excel tidak ditemukan. Pastikan file berada di folder aplikasi "
        "atau di dalam folder data."
    )
    st.stop()

try:
    df = load_data(str(DATA_PATH))
except Exception as error:
    st.error(f"Gagal membaca dataset: {error}")
    st.stop()

# ============================================================
# 4. BASIS PENGETAHUAN, BASIS ATURAN, DAN MESIN INFERENSI
#    METODE FORWARD CHAINING
# ============================================================

ATRIBUT_ATURAN = [
    "daerah",
    "bahan",
    "cara",
    "sumber bunyi",
    "bentuk",
]


def normalisasi_teks(value):
    """
    Menyamakan format teks agar pencocokan fakta lebih konsisten.
    """
    return re.sub(
        r"\s+",
        " ",
        str(value).strip().casefold()
    )


def split_values(value):
    """
    Memisahkan nilai atribut yang memiliki beberapa pilihan.

    Contoh:
    'Bambu; Kayu; Logam'
    menjadi:
    ['bambu', 'kayu', 'logam']
    """
    return [
        normalisasi_teks(part)
        for part in re.split(r"[;,\n]+", str(value))
        if part.strip()
    ]


def is_match(rule_value, user_value):
    """
    Memeriksa apakah fakta pengguna sesuai dengan
    kondisi atribut pada basis aturan.
    """
    rule_parts = split_values(rule_value)
    user = normalisasi_teks(user_value)

    if not user:
        return False

    return any(
        user == part
        or user in part
        or part in user
        for part in rule_parts
    )


# ------------------------------------------------------------
# 4.1 PEMBENTUKAN BASIS ATURAN
# ------------------------------------------------------------

def build_rule_base(dataset):
    """
    Membentuk aturan produksi IF-THEN berdasarkan
    karakteristik alat musik dalam dataset.

    Bentuk aturan:
    IF daerah = ...
       AND bahan = ...
       AND cara = ...
       AND sumber bunyi = ...
       AND bentuk = ...
    THEN nama alat musik = ...

    Aturan dibentuk dari data Excel yang telah dimuat.
    """

    rule_base = []

    for _, row in dataset.iterrows():

        kondisi = {}

        for atribut in ATRIBUT_ATURAN:

            nilai = str(row.get(atribut, "")).strip()

            if nilai and nilai.lower() not in ["nan", "none"]:
                kondisi[atribut] = nilai

        if not kondisi:
            continue

        aturan = {
            "id_aturan": len(rule_base) + 1,
            "kondisi": kondisi,
            "kesimpulan": row["nama"],
            "data_alat": row.to_dict(),
        }

        rule_base.append(aturan)

    return rule_base


BASIS_ATURAN = build_rule_base(df)


# ------------------------------------------------------------
# 4.2 MEMORI KERJA
# ------------------------------------------------------------

def buat_memori_kerja(fakta_pengguna):
    """
    Memori kerja menyimpan fakta awal yang diberikan pengguna.

    Fakta yang dipilih 'Tidak tahu' tidak dimasukkan.
    """

    working_memory = {}

    for atribut, nilai in fakta_pengguna.items():

        if nilai and nilai != "Tidak tahu":
            working_memory[atribut] = nilai

    return working_memory


# ------------------------------------------------------------
# 4.3 MESIN INFERENSI FORWARD CHAINING
# ------------------------------------------------------------

def forward_chaining(fakta_pengguna, rule_base):
    """
    Proses Forward Chaining:

    1. Membaca fakta awal dari pengguna.
    2. Menyimpan fakta ke memori kerja.
    3. Memeriksa kondisi aturan IF-THEN.
    4. Mengaktifkan aturan yang seluruh fakta
       pilihannya sesuai dengan kondisi aturan.
    5. Menghasilkan kesimpulan berupa alat musik.

    Jika beberapa aturan aktif, sistem menampilkan
    beberapa kemungkinan kesimpulan.
    """

    working_memory = buat_memori_kerja(fakta_pengguna)

    hasil = []
    aturan_aktif = []

    if not working_memory:
        return hasil, aturan_aktif, working_memory

    for aturan in rule_base:

        kondisi = aturan["kondisi"]

        fakta_cocok = []

        # Semua fakta yang dipilih pengguna harus cocok
        # dengan kondisi aturan yang bersangkutan.
        for atribut, fakta in working_memory.items():

            nilai_aturan = kondisi.get(atribut, "")

            if is_match(nilai_aturan, fakta):
                fakta_cocok.append(atribut)
            else:
                break

        # Aturan aktif apabila seluruh fakta pengguna
        # sesuai dengan kondisi aturan.
        if len(fakta_cocok) == len(working_memory):

            aturan_aktif.append(aturan)

            kesimpulan = aturan["data_alat"].copy()

            kesimpulan["_fakta_cocok"] = fakta_cocok
            kesimpulan["_id_aturan"] = aturan["id_aturan"]

            hasil.append(kesimpulan)

    # Menghilangkan hasil identik tanpa menghapus
    # alat musik yang berbeda daerah.
    hasil_unik = []
    identitas_hasil = set()

    for item in hasil:

        identitas = (
            normalisasi_teks(item.get("nama", "")),
            normalisasi_teks(item.get("daerah", "")),
        )

        if identitas not in identitas_hasil:
            identitas_hasil.add(identitas)
            hasil_unik.append(item)

    return hasil_unik, aturan_aktif, working_memory


# ------------------------------------------------------------
# 4.4 PENJELASAN HASIL UNTUK PENGGUNA
# ------------------------------------------------------------

def buat_alasan_sederhana(alat):

    bagian = []

    if alat.get("daerah"):
        bagian.append(
            f"berasal dari {alat['daerah']}"
        )

    if alat.get("bahan"):
        bagian.append(
            f"menggunakan bahan {alat['bahan']}"
        )

    if alat.get("cara"):
        bagian.append(
            f"dimainkan dengan cara {alat['cara'].lower()}"
        )

    if bagian:
        kalimat = (
            "Alat musik ini sesuai karena "
            + ", ".join(bagian)
            + "."
        )
    else:
        kalimat = (
            "Alat musik ini sesuai dengan fakta "
            "yang kamu pilih."
        )

    if alat.get("sumber bunyi"):
        kalimat += (
            f" Sumber bunyinya adalah "
            f"{alat['sumber bunyi']}."
        )

    return kalimat


def unique_options(series):
    values = set()
    for value in series.dropna().astype(str):
        for part in split_values(value):
            if part:
                values.add(part.capitalize())
    return sorted(values)


# ------------------------------------------------------------
# 4.5 STATISTIK BAHAN UNTUK VISUALISASI
# ------------------------------------------------------------

def ekstrak_kategori_bahan(series):

    kategori = {
        "Bambu": 0,
        "Kayu": 0,
        "Logam": 0,
        "Kulit": 0,
        "Lainnya": 0,
    }

    for val in series.dropna().astype(str):

        teks = val.casefold()
        cocok = False

        if "bambu" in teks:
            kategori["Bambu"] += 1
            cocok = True

        if "kayu" in teks:
            kategori["Kayu"] += 1
            cocok = True

        if any(
            k in teks
            for k in [
                "logam",
                "perunggu",
                "besi",
                "tembaga",
                "kuningan",
            ]
        ):
            kategori["Logam"] += 1
            cocok = True

        if "kulit" in teks:
            kategori["Kulit"] += 1
            cocok = True

        if not cocok and teks.strip():
            kategori["Lainnya"] += 1

    return pd.Series(kategori)


# ------------------------------------------------------------
# 4.6 DATA PETA BUDAYA
# ------------------------------------------------------------

def bangun_data_peta(dataset):

    rows = []

    for _, row in dataset.iterrows():

        daerah_raw = str(
            row.get("daerah", "")
        ).strip()

        daerah_cf = daerah_raw.casefold()

        for kunci, (lat, lon) in KOORDINAT_WILAYAH.items():

            if kunci in daerah_cf:

                rows.append({
                    "lat": lat,
                    "lon": lon,
                    "daerah": daerah_raw,
                    "nama": row.get("nama", ""),
                })

                break

    if not rows:
        return pd.DataFrame(
            columns=[
                "lat",
                "lon",
                "daerah",
                "jumlah_instrumen",
            ]
        )

    peta_df = pd.DataFrame(rows)

    return (
        peta_df
        .groupby(
            ["lat", "lon", "daerah"],
            as_index=False
        )
        .agg(
            jumlah_instrumen=("nama", "count")
        )
    )


# ------------------------------------------------------------
# 4.7 MEMORI SESSION UNTUK FITUR PEMBELAJARAN
# ------------------------------------------------------------

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []

if "instrumen_dipelajari" not in st.session_state:
    st.session_state.instrumen_dipelajari = []

if "lencana" not in st.session_state:
    st.session_state.lencana = []

# ============================================================
# 5. NAVIGASI (BELAJAR BUDAYA NUSANTARA)
# ============================================================

st.sidebar.title("🎼 BELAJAR BUDAYA NUSANTARA")
st.sidebar.caption("Alat Musik Tradisional Indonesia")

menu = st.sidebar.radio(
    "Menu Utama",
    [
        "Beranda",
        "Kenali Alat Musik",
        "Ensiklopedia",
        "Jelajah Peta Budaya",
        "Kuis & Tantangan",
        "Statistik Budaya",
        "Tentang Aplikasi",
    ],
)

st.sidebar.divider()

st.sidebar.metric(
    "Lencana Diraih",
    len(st.session_state.lencana)
)

# ============================================================
# 6. BERANDA
# ============================================================

if menu == "Beranda":
    st.markdown(
        """
        <section class="hero-box">
            <div class="hero-subtitle">BELAJAR BUDAYA NUSANTARA</div>
            <div class="hero-title">Mengenal Alat Musik Tradisional Indonesia</div>
            <p>
                Belajar seni budaya dan warisan daerah Indonesia dengan cara yang seru.
                Pilih fakta ciri alat musik untuk mengenalinya lewat mesin inferensi
                Forward Chaining, jelajahi ensiklopedia, atau ikuti kuis bertingkat.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("✨ Alat Musik Pilihan untuk Dipelajari")
    pilihan = df.sample(min(3, len(df)), random_state=42)
    cols = st.columns(3)

    for index, (_, alat) in enumerate(pilihan.iterrows()):
        with cols[index]:
            st.markdown(
                f"""
                <div class="instrument-card">
                    <h3>{alat['nama']}</h3>
                    <span class="gold-badge">{alat['daerah']}</span>
                    <p><b>Cara memainkan:</b><br>{alat['cara']}</p>
                    <p><b>Sumber bunyi:</b><br>{alat['sumber bunyi']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ============================================================
# 7. KENALI ALAT MUSIK (IDENTIFIKASI FORWARD CHAINING)
# ============================================================

elif menu == "Kenali Alat Musik":
    st.title("🔎 Kenali Alat Musik")
    st.write(
        "Pilih fakta ciri alat musik yang kamu ketahui. Kalau belum tahu, pilih **Tidak tahu** saja."
    )

    with st.form("form_identifikasi"):
        pilihan = {}
        kolom = st.columns(2)
        for index, (key, label) in enumerate(ATRIBUT.items()):
            with kolom[index % 2]:
                opsi = unique_options(df[key])
                pilihan[key] = st.selectbox(label, ["Tidak tahu"] + opsi)

        submit = st.form_submit_button("✨ Identifikasi Sekarang", use_container_width=True)

    # ============================================================
    # PROSES IDENTIFIKASI DENGAN FORWARD CHAINING
    # ============================================================

    if submit:

        # Fakta awal berasal dari pilihan pengguna.
        fakta = {
            key: value
            for key, value in pilihan.items()
            if value != "Tidak tahu"
        }

        if not fakta:

            st.warning(
                "Pilih minimal satu karakteristik "
                "alat musik terlebih dahulu."
            )

        else:

            # Jalankan mesin inferensi.
            hasil, aturan_aktif, working_memory = (
                forward_chaining(
                    fakta,
                    BASIS_ATURAN
                )
            )

            # Simpan riwayat identifikasi.
            st.session_state.riwayat.append({
                "fakta": working_memory,
                "jumlah_hasil": len(hasil),
            })

            st.divider()
            st.subheader("Hasil Identifikasi")

            # ----------------------------------------------------
            # MENAMPILKAN FAKTA AWAL
            # ----------------------------------------------------

            with st.expander(
                "🧠 Fakta yang Dimasukkan",
                expanded=False
            ):

                for key, value in working_memory.items():

                    st.markdown(
                        f"**{ATRIBUT[key]}:** {value}"
                    )

            # ----------------------------------------------------
            # MENAMPILKAN ATURAN YANG AKTIF
            # ----------------------------------------------------

            if aturan_aktif:

                st.success(
                    f"Mesin inferensi menemukan "
                    f"{len(aturan_aktif)} aturan yang sesuai."
                )

                with st.expander(
                    "📋 Lihat Aturan IF–THEN yang Aktif",
                    expanded=False
                ):

                    for aturan in aturan_aktif:

                        kondisi_text = " AND ".join(
                            [
                                f"{ATRIBUT.get(k, k)} = {v}"
                                for k, v in aturan["kondisi"].items()
                            ]
                        )

                        st.markdown(
                            f"**IF** {kondisi_text}"
                        )

                        st.markdown(
                            f"**THEN** alat musik = "
                            f"{aturan['kesimpulan']}"
                        )

                        st.divider()

            # ----------------------------------------------------
            # HASIL KESIMPULAN
            # ----------------------------------------------------

            if hasil:

                st.info(
                    f"Ditemukan {len(hasil)} "
                    "kesimpulan alat musik yang sesuai."
                )

                for nomor, alat in enumerate(
                    hasil,
                    start=1
                ):

                    with st.expander(
                        f"🎵 {nomor}. {alat['nama']}",
                        expanded=(nomor == 1)
                    ):

                        st.info(
                            buat_alasan_sederhana(alat)
                        )

                        col1, col2 = st.columns(2)

                        with col1:

                            st.markdown(
                                f"**Daerah asal:** "
                                f"{alat['daerah']}"
                            )

                            st.markdown(
                                f"**Bahan:** "
                                f"{alat['bahan']}"
                            )

                            st.markdown(
                                f"**Cara memainkan:** "
                                f"{alat['cara']}"
                            )

                        with col2:

                            st.markdown(
                                f"**Sumber bunyi:** "
                                f"{alat['sumber bunyi']}"
                            )

                            st.markdown(
                                f"**Bentuk:** "
                                f"{alat['bentuk']}"
                            )

                        st.markdown(
                            "**Deskripsi alat musik**"
                        )

                        st.write(
                            alat.get(
                                "deskripsi",
                                "Deskripsi belum tersedia."
                            )
                        )

                        st.markdown(
                            "**Referensi**"
                        )

                        st.write(
                            alat.get(
                                "refrensi",
                                "Referensi belum tersedia."
                            )
                        )

                        st.caption(
                            "Fakta yang sesuai: "
                            + ", ".join(
                                ATRIBUT[k]
                                for k in alat["_fakta_cocok"]
                            )
                        )

            else:

                st.warning(
                    "Belum ditemukan aturan yang sesuai "
                    "dengan fakta yang kamu pilih."
                )

                st.info(
                    "Coba pilih karakteristik lain, "
                    "atau tambahkan fakta yang kamu ketahui "
                    "agar sistem dapat melakukan identifikasi."
                )

# ============================================================
# 8. ENSIKLOPEDIA & FITUR BANDINGKAN
# ============================================================

elif menu == "Ensiklopedia":
    st.markdown(
        """
        <section class="hero-box">
            <div class="hero-subtitle">DIGITAL CULTURAL COLLECTION</div>
            <div class="hero-title">Ensiklopedia & Bandingkan Alat Musik</div>
            <p>
                Pelajari cerita alat musik tradisional dan bandingkan dua alat musik
                agar kamu tahu persamaan serta perbedaannya.
            </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    tab_ensik, tab_banding = st.tabs(["📖 Baca Ensiklopedia", "⚖️ Bandingkan 2 Alat Musik"])

    daftar_nama = sorted(df["nama"].dropna().astype(str).unique())

    with tab_ensik:
        pilihan_nama = st.selectbox(
            "Cari atau pilih alat musik",
            daftar_nama,
            help="Ketik nama alat musik untuk mencari dengan cepat.",
        )

        if pilihan_nama not in st.session_state.instrumen_dipelajari:
            st.session_state.instrumen_dipelajari.append(pilihan_nama)

        data_alat = df[df["nama"].astype(str) == pilihan_nama].iloc[0]
        st.divider()

        col_info, col_attributes = st.columns([1.15, 1.85], gap="large")

        with col_info:
            st.markdown(
                f'<div class="instrument-card"><h3>{pilihan_nama}</h3>'
                f'<span class="gold-badge">{data_alat["daerah"] or "Daerah belum tercatat"}</span></div>',
                unsafe_allow_html=True,
            )

            st.markdown("#### 🖼️ Jelajahi Foto")
            query_foto = quote_plus(
                f'{pilihan_nama} alat musik tradisional {data_alat["daerah"]} Indonesia'
            )
            google_images_url = "https://www.google.com/search?tbm=isch&q=" + query_foto
            google_search_url = "https://www.google.com/search?q=" + query_foto
            commons_url = "https://commons.wikimedia.org/w/index.php?search=" + query_foto

            st.link_button("🔍 Lihat Foto di Google Images", google_images_url, use_container_width=True)
            st.link_button("🌐 Cari Informasi di Google", google_search_url, use_container_width=True)
            st.link_button("🏛️ Cari Foto di Wikimedia Commons", commons_url, use_container_width=True)

            st.caption(
                "Link membuka hasil pencarian. Pilih foto yang sesuai dan "
                "perhatikan izin penggunaan jika ingin mengunduh atau memakai foto."
            )

        with col_attributes:
            st.markdown("#### 🪇 Identitas Alat Musik")
            detail_fields = [
                ("Daerah asal", "daerah"),
                ("Bahan", "bahan"),
                ("Cara memainkan", "cara"),
                ("Sumber bunyi", "sumber bunyi"),
                ("Bentuk", "bentuk"),
            ]
            for label, key in detail_fields:
                value = str(data_alat.get(key, "")).strip()
                st.markdown(f"**{label}:** {value if value else 'Belum tersedia'}")

            st.markdown("#### 📖 Deskripsi & Fakta")
            deskripsi = str(data_alat.get("deskripsi", "")).strip()
            st.write(deskripsi if deskripsi else "Deskripsi belum tersedia di dataset.")

            st.markdown("#### 📚 Referensi Dataset")
            referensi = str(data_alat.get("refrensi", "")).strip()
            if referensi and referensi.lower() not in ["nan", "none"]:
                if referensi.startswith(("https://", "http://")):
                    st.link_button("Buka referensi sumber", referensi, use_container_width=True)
                else:
                    st.write(referensi)
            else:
                st.info("Sumber referensi belum diisi pada kolom 'refrensi' di Excel.")

    with tab_banding:
        st.subheader("Bandingkan Dua Alat Musik")
        st.write("Pilih dua alat musik untuk melihat perbedaan daerah asal, bahan, cara main, dan sumber bunyi.")

        default_a = daftar_nama.index("Angklung") if "Angklung" in daftar_nama else 0
        default_b = daftar_nama.index("Sasando") if "Sasando" in daftar_nama else min(1, len(daftar_nama) - 1)

        b1, b2 = st.columns(2)
        with b1:
            nama_a = st.selectbox("Alat Musik Pertama", daftar_nama, index=default_a, key="banding_a")
        with b2:
            nama_b = st.selectbox("Alat Musik Kedua", daftar_nama, index=default_b, key="banding_b")

        row_a = df[df["nama"] == nama_a].iloc[0]
        row_b = df[df["nama"] == nama_b].iloc[0]

        tabel_banding = pd.DataFrame({
            "Aspek": ["Daerah Asal", "Bahan", "Cara Memainkan", "Sumber Bunyi", "Bentuk"],
            nama_a: [row_a["daerah"], row_a["bahan"], row_a["cara"], row_a["sumber bunyi"], row_a["bentuk"]],
            nama_b: [row_b["daerah"], row_b["bahan"], row_b["cara"], row_b["sumber bunyi"], row_b["bentuk"]],
        })
        st.dataframe(tabel_banding, use_container_width=True, hide_index=True)

# ============================================================
# 9. JELAJAH PETA BUDAYA
# ============================================================

elif menu == "Jelajah Peta Budaya":
    st.title("🗺️ Jelajah Peta Budaya")
    st.write("Lihat persebaran daerah asal alat musik tradisional yang tercatat di dataset.")

    peta_df = bangun_data_peta(df)
    if not peta_df.empty:
        st.map(peta_df, latitude="lat", longitude="lon", size="jumlah_instrumen", color="#d4af37")
        st.caption("Titik peta menampilkan lokasi daerah yang cocok dengan data di dataset Excel.")
    else:
        st.info("Koordinat peta belum dapat dipetakan dari nama daerah pada dataset saat ini.")

    st.subheader("Saring Berdasarkan Daerah & Sumber Bunyi")
    search = st.text_input("Cari alat musik atau daerah", placeholder="Contoh: Angklung, Jawa Barat, Bambu...")
    filtered = df.copy()

    if search.strip():
        term = search.strip().casefold()
        mask = filtered.apply(
            lambda row: row.astype(str).str.casefold().str.contains(term, regex=False).any(),
            axis=1,
        )
        filtered = filtered[mask]

    col1, col2 = st.columns(2)
    with col1:
        daerah_options = ["Semua daerah"] + sorted(df["daerah"].dropna().unique().tolist())
        daerah = st.selectbox("Filter daerah", daerah_options)
    with col2:
        bunyi_options = ["Semua sumber bunyi"] + sorted(df["sumber bunyi"].dropna().unique().tolist())
        bunyi = st.selectbox("Filter sumber bunyi", bunyi_options)

    if daerah != "Semua daerah":
        filtered = filtered[filtered["daerah"] == daerah]
    if bunyi != "Semua sumber bunyi":
        filtered = filtered[filtered["sumber bunyi"] == bunyi]

    st.metric("Jumlah Alat Musik Sesuai Filter", len(filtered))
    st.dataframe(filtered[["nama", "daerah", "bahan", "cara", "sumber bunyi"]], use_container_width=True, hide_index=True)

    st.download_button(
        "⬇️ Unduh Data Hasil Filter (CSV)",
        data=filtered.to_csv(index=False).encode("utf-8-sig"),
        file_name="dataset_alat_musik.csv",
        mime="text/csv",
        use_container_width=True,
    )

# ============================================================
# 10. KUIS & TANTANGAN (BERTINGKAT + MISI HARIAN)
# ============================================================

elif menu == "Kuis & Tantangan":
    st.title("🎯 Kuis & Tantangan Budaya")

    tab_kuis, tab_misi = st.tabs(["🧠 Kuis Bertingkat", "🏅 Misi Budaya Harian"])

    with tab_kuis:
        level_kuis = st.radio(
            "Pilih Level Kuis",
            ["Level 1 (Dasar)", "Level 2 (Menengah)", "Level 3 (Analisis)"],
            horizontal=True,
        )

        if "quiz_alat" not in st.session_state or st.session_state.get("quiz_level") != level_kuis:
            st.session_state.quiz_alat = df.sample(1).iloc[0].to_dict()
            st.session_state.quiz_level = level_kuis
            st.session_state.quiz_score = st.session_state.get("quiz_score", 0)
            st.session_state.quiz_done = False
            st.session_state.quiz_answered = False

        alat = st.session_state.quiz_alat

        if level_kuis == "Level 1 (Dasar)":
            petunjuk_html = f"""
                <h3>Tebak Nama Alat Musik (Level 1)</h3>
                <p><b>Asal Daerah:</b> {alat['daerah']}</p>
                <p><b>Cara Memainkan:</b> {alat['cara']}</p>
            """
        elif level_kuis == "Level 2 (Menengah)":
            petunjuk_html = f"""
                <h3>Tebak Alat Musik dari Bahan & Cara Main (Level 2)</h3>
                <p><b>Asal Daerah:</b> {alat['daerah']}</p>
                <p><b>Bahan:</b> {alat['bahan']}</p>
                <p><b>Cara Memainkan:</b> {alat['cara']}</p>
            """
        else:
            petunjuk_html = f"""
                <h3>Analisis Karakteristik Instrumen (Level 3)</h3>
                <p><b>Sumber Bunyi:</b> {alat['sumber bunyi']}</p>
                <p><b>Bentuk:</b> {alat['bentuk']}</p>
                <p><b>Bahan & Cara Main:</b> {alat['bahan']} • {alat['cara']}</p>
                <p><b>Petunjuk Deskripsi:</b> {alat['deskripsi'][:180]}{'...' if len(alat['deskripsi']) > 180 else ''}</p>
            """

        st.markdown(f'<div class="instrument-card">{petunjuk_html}</div>', unsafe_allow_html=True)

        jawaban = st.selectbox(
            "Apa nama alat musik tersebut?",
            ["Pilih jawaban"] + sorted(df["nama"].unique().tolist()),
        )

        if st.button("Periksa Jawaban") and not st.session_state.quiz_answered:
            if jawaban == "Pilih jawaban":
                st.warning("Silakan pilih jawaban terlebih dahulu.")
            elif jawaban.casefold() == alat["nama"].casefold():
                st.success(f"Hebat, jawabanmu benar! Itu adalah **{alat['nama']}**.")
                st.session_state.quiz_score += 1
                st.session_state.quiz_done = True
                st.session_state.quiz_answered = True
            else:
                st.error(f"Belum tepat. Jawaban yang benar adalah **{alat['nama']}**.")
                st.session_state.quiz_done = True
                st.session_state.quiz_answered = True

        if st.session_state.quiz_done:
            st.metric("Total Skor Benar", st.session_state.quiz_score)
            if st.button("Soal Berikutnya"):
                st.session_state.quiz_alat = df.sample(1).iloc[0].to_dict()
                st.session_state.quiz_done = False
                st.session_state.quiz_answered = False
                st.rerun()

    with tab_misi:
        st.subheader("Misi Budaya Harian")
        st.write("Buka halaman **Ensiklopedia** untuk membaca alat musik, lalu klaim lencana misimu di sini.")

        jumlah_baca = len(st.session_state.instrumen_dipelajari)
        st.write(f"Alat musik yang sudah kamu buka di Ensiklopedia sesi ini: **{jumlah_baca}**")

        misi_1_selesai = jumlah_baca >= 3
        st.markdown("**Misi 1:** Pelajari minimal **3 alat musik** di menu Ensiklopedia.")
        if misi_1_selesai:
            if st.button("🏅 Klaim Lencana: Penjelajah Budaya Pemula"):
                if "Penjelajah Budaya Pemula" not in st.session_state.lencana:
                    st.session_state.lencana.append("Penjelajah Budaya Pemula")
                st.success("Lencana **Penjelajah Budaya Pemula** berhasil diraih!")
        else:
            st.caption(f"Progres: {jumlah_baca}/3 alat musik.")

        if st.session_state.lencana:
            st.divider()
            st.markdown("**Lencana yang Sudah Kamu Kumpulkan:**")
            for l in st.session_state.lencana:
                st.markdown(f'<span class="gold-badge">🏅 {l}</span>', unsafe_allow_html=True)

# ============================================================
# 11. STATISTIK BUDAYA
# ============================================================

elif menu == "Statistik Budaya":
    st.title("📊 Statistik Budaya Nusantara")
    st.write("Grafik ringkas untuk menjawab pertanyaan seputar koleksi alat musik di dataset.")

    st.subheader("1. Daerah mana yang memiliki koleksi alat musik terbanyak di aplikasi?")
    top_daerah = df["daerah"].replace("", "Tidak tercatat").value_counts().head(10)
    st.bar_chart(top_daerah, color="#d4af37", horizontal=True)

    c_kiri, c_kanan = st.columns(2)
    with c_kiri:
        st.subheader("2. Bahan apa yang paling banyak digunakan?")
        bahan_s = ekstrak_kategori_bahan(df["bahan"])
        st.bar_chart(bahan_s, color="#e5c168")

    with c_kanan:
        st.subheader("3. Cara memainkan apa yang paling sering ditemukan?")
        cara_s = df["cara"].replace("", "Tidak tercatat").value_counts().head(8)
        st.bar_chart(cara_s, color="#c59b32")

# ============================================================
# 12. TENTANG APLIKASI
# ============================================================

elif menu == "Tentang Aplikasi":
    st.title("ℹ️ Tentang Aplikasi")
    st.subheader("Tujuan Pembelajaran")
    st.write(
        "Aplikasi ini membantu pengguna mengenal alat musik tradisional Indonesia "
        "melalui identifikasi ciri, ensiklopedia, perbandingan, kuis bertingkat, "
        "peta sebaran, dan visualisasi data budaya."
    )
    st.subheader("Metode Forward Chaining")
    st.write(
        "Sistem menyimpan pilihan pengguna sebagai fakta di memori kerja, "
        "memeriksanya terhadap basis aturan IF–THEN yang dibentuk dari dataset, "
        "lalu menampilkan seluruh kesimpulan yang memenuhi fakta."
    )
    st.subheader("Teknologi")
    st.write("Python • Streamlit • Pandas • OpenPyXL • Forward Chaining")
    st.caption(f"Dataset aktif: {DATA_PATH.name} • Sheet: {SHEET_NAME}")

# ============================================================
# 13. FOOTER
# ============================================================

st.markdown(
    """
    <div class="luxury-footer">
        ✦ BELAJAR BUDAYA NUSANTARA · SISTEM PAKAR ALAT MUSIK TRADISIONAL ✦
    </div>
    """,
    unsafe_allow_html=True,
)