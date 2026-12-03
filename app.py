import streamlit as st
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image

st.set_page_config(
    page_title="PaddyCare AI - Deteksi Penyakit Padi",
    page_icon="🌾",
    layout="centered",
    initial_sidebar_state="collapsed",
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
    --forest: #14452b;
    --forest-2: #1c5a38;
    --leaf: #2f8f4e;
    --leaf-soft: #5fb27a;
    --mint: #eef6f0;
    --mint-2: #dcebe0;
    --line: #d4e4d9;
    --ink: #17271d;
    --muted: #5b6e61;
    --warn: #b4492f;
    --warn-soft: #fbefeb;
}

html, body, .stApp, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
.stApp { background: #ffffff; color: var(--ink); }

[data-testid="stSidebar"], [data-testid="collapsedControl"],
[data-testid="stHeader"], #MainMenu, footer { display: none !important; }
.block-container {
    max-width: 920px !important;
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
}

.topbar { display: flex; align-items: center; justify-content: space-between; padding: 6px 4px 18px 4px; }
.brand { display: flex; align-items: center; gap: 10px; }
.brand-mark { width: 36px; height: 36px; border-radius: 10px; background: var(--forest); display: flex; align-items: center; justify-content: center; }
.brand-name { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.2rem; color: var(--forest); letter-spacing: -0.01em; }
.topbar-note { font-size: 0.85rem; color: var(--muted); }

.hero {
    position: relative; overflow: hidden;
    background:
        repeating-linear-gradient(115deg, rgba(255,255,255,0.045) 0 2px, transparent 2px 26px),
        linear-gradient(135deg, var(--forest) 0%, var(--forest-2) 60%, #23724a 100%);
    border-radius: 22px; padding: 44px 40px 38px 40px; color: #ffffff;
}
.hero h1 {
    font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 2.55rem;
    line-height: 1.08; letter-spacing: -0.025em; color: #ffffff !important;
    margin: 0 0 14px 0; padding: 0; max-width: 560px;
}
.hero p { color: #d3e8da; font-size: 1.02rem; line-height: 1.6; max-width: 540px; margin: 0 0 26px 0; }
.hero-stats { display: flex; gap: 12px; flex-wrap: wrap; }
.hero-stat { background: rgba(255,255,255,0.10); border: 1px solid rgba(255,255,255,0.18); border-radius: 12px; padding: 10px 16px; }
.hero-stat b { display: block; font-size: 1.25rem; font-family: 'Bricolage Grotesque', sans-serif; }
.hero-stat span { font-size: 0.8rem; color: #c3ddcb; }
.hero-leaf { position: absolute; right: -30px; bottom: -40px; opacity: 0.13; }

.sec { margin: 38px 0 6px 0; }
.sec h2 { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.55rem; font-weight: 700; color: var(--forest); letter-spacing: -0.015em; margin: 0 0 4px 0; padding: 0; }
.sec p { color: var(--muted); font-size: 0.96rem; margin: 0 0 14px 0; }

[data-testid="stFileUploader"] { width: 100%; }
[data-testid="stFileUploaderDropzone"] {
    background: var(--mint); border: 2px dashed var(--leaf-soft); border-radius: 16px;
    padding: 30px 22px; transition: background 0.15s ease, border-color 0.15s ease;
}
[data-testid="stFileUploaderDropzone"]:hover { background: var(--mint-2); border-color: var(--leaf); }
[data-testid="stFileUploaderDropzoneInstructions"] > div > span,
[data-testid="stFileUploaderDropzoneInstructions"] > div > small { display: none; }
[data-testid="stFileUploaderDropzoneInstructions"] > div::before {
    content: "Seret foto daun padi ke sini"; display: block; font-weight: 600; font-size: 1rem; color: var(--forest);
}
[data-testid="stFileUploaderDropzoneInstructions"] > div::after {
    content: "Format JPG, JPEG, atau PNG. Maksimal 200 MB."; display: block; font-size: 0.82rem; color: var(--muted); margin-top: 3px;
}
[data-testid="stFileUploaderDropzone"] button {
    background: #ffffff !important; color: var(--forest) !important;
    border: 1.5px solid var(--leaf) !important; border-radius: 10px !important;
    font-size: 0 !important; padding: 8px 18px !important; font-weight: 600 !important;
}
[data-testid="stFileUploaderDropzone"] button::after { content: "Pilih file"; font-size: 0.9rem; }
[data-testid="stFileUploaderDropzone"] button:hover { background: var(--mint) !important; }

div.stButton { width: 100%; }
div.stButton > button {
    width: 100% !important;
    background: linear-gradient(180deg, #2f8f4e 0%, #247a41 100%) !important;
    color: #ffffff !important; border: none !important; border-radius: 14px !important;
    padding: 15px 24px !important; font-size: 1.02rem !important; font-weight: 700 !important;
    letter-spacing: 0.01em; box-shadow: 0 6px 14px rgba(36, 122, 65, 0.25);
    transition: background 0.15s ease, box-shadow 0.15s ease;
}
div.stButton > button:hover {
    background: linear-gradient(180deg, #247a41 0%, #1a6232 100%) !important;
    box-shadow: 0 8px 18px rgba(26, 98, 50, 0.3);
}
div.stButton > button:focus-visible { outline: 3px solid #a7d7b5 !important; outline-offset: 2px; }
div.stButton > button p { color: #ffffff !important; font-weight: 700; }

.result { border: 1px solid var(--line); border-radius: 18px; background: #ffffff; padding: 24px 24px 20px 24px; border-left: 7px solid var(--warn); }
.result.ok { border-left-color: var(--leaf); background: #f8fcf9; }
.badge { display: inline-block; font-size: 0.78rem; font-weight: 700; padding: 4px 11px; border-radius: 999px; background: var(--warn-soft); color: var(--warn); }
.result.ok .badge { background: var(--mint-2); color: var(--forest); }
.result h3 { font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.5rem; margin: 10px 0 6px 0; padding: 0; color: var(--ink); letter-spacing: -0.01em; }
.result p { color: #3d5045; font-size: 0.96rem; line-height: 1.6; margin: 0; }

.meter-head { display: flex; justify-content: space-between; font-size: 0.88rem; margin: 18px 0 6px 0; }
.meter-head b { color: var(--forest); }
.meter { height: 10px; background: var(--mint-2); border-radius: 999px; overflow: hidden; }
.meter > div { height: 100%; background: var(--leaf); border-radius: 999px; }
.result:not(.ok) .meter > div { background: var(--warn); }

.alt-row { display: flex; align-items: center; gap: 10px; font-size: 0.85rem; margin-top: 8px; color: var(--muted); }
.alt-row .nm { width: 52%; }
.alt-row .bar { flex: 1; height: 6px; background: var(--mint-2); border-radius: 999px; overflow: hidden; }
.alt-row .bar > div { height: 100%; background: var(--leaf-soft); }
.alt-row .pc { width: 46px; text-align: right; font-variant-numeric: tabular-nums; }

.panel-title { font-weight: 700; color: var(--forest); font-size: 0.98rem; margin: 0 0 8px 0; }
.rec { background: var(--mint); border-radius: 14px; padding: 16px 18px; margin-top: 14px; }
.rec ul { margin: 0; padding-left: 18px; }
.rec li { font-size: 0.92rem; color: #2c4034; margin-bottom: 5px; line-height: 1.5; }
.lowconf { background: #fff7e6; border: 1px solid #f1d9a6; color: #7a5a12; border-radius: 12px; padding: 11px 14px; font-size: 0.88rem; margin-top: 14px; }

.grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; }
.feat { border: 1px solid var(--line); border-radius: 16px; padding: 20px; background: #ffffff; display: flex; gap: 14px; }
.feat-ic { flex: 0 0 44px; height: 44px; border-radius: 12px; background: var(--mint); display: flex; align-items: center; justify-content: center; }
.feat h4 { margin: 0 0 4px 0; padding: 0; font-size: 1rem; color: var(--forest); font-weight: 700; }
.feat p { margin: 0; font-size: 0.88rem; color: var(--muted); line-height: 1.55; }

.chips { display: flex; flex-wrap: wrap; gap: 8px; }
.chip { border: 1px solid var(--line); background: #ffffff; border-radius: 999px; padding: 7px 14px; font-size: 0.86rem; color: var(--ink); display: flex; align-items: center; gap: 8px; }
.chip i { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }
.chip small { color: var(--muted); font-size: 0.76rem; }

.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; }
.step { background: var(--mint); border-radius: 16px; padding: 18px 18px 16px 18px; }
.step .n { width: 28px; height: 28px; border-radius: 50%; background: var(--forest); color: #fff; font-weight: 700; font-size: 0.86rem; display: flex; align-items: center; justify-content: center; margin-bottom: 10px; }
.step h4 { margin: 0 0 4px 0; padding: 0; font-size: 0.98rem; color: var(--forest); }
.step p { margin: 0; font-size: 0.86rem; color: #4a5f52; line-height: 1.5; }

.tips { border: 1px solid var(--line); border-radius: 16px; padding: 20px 22px; background: #ffffff; }
.tips ul { margin: 0; padding-left: 18px; columns: 2; column-gap: 28px; }
.tips li { font-size: 0.9rem; color: #33483a; margin-bottom: 7px; break-inside: avoid; line-height: 1.5; }

.disclaimer { margin-top: 30px; padding: 14px 18px; border-radius: 12px; background: var(--mint); font-size: 0.84rem; color: #46594d; line-height: 1.55; }
.foot { text-align: center; color: var(--muted); font-size: 0.82rem; margin-top: 22px; }

[data-testid="stDialog"] div[role="dialog"] { border-radius: 18px; }

@media (max-width: 720px) {
    .hero { padding: 30px 22px 26px 22px; }
    .hero h1 { font-size: 1.85rem; }
    .grid, .steps { grid-template-columns: 1fr; }
    .tips ul { columns: 1; }
    .topbar-note { display: none; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


def svg(path, size=22, color="#2f8f4e", stroke=1.8):
    return (
        f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" '
        f'stroke-linejoin="round">{path}</svg>'
    )


ICON_LEAF = '<path d="M5 19c0-9 5-14 14-14 0 9-5 14-14 14z"/><path d="M5 19l8-8"/>'
ICON_BARS = '<path d="M5 20V10M12 20V4M19 20v-7"/>'
ICON_CLIP = '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>'
ICON_CAM = '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>'

class_mapping = {
    0: 'Bacterial Leaf Blight (Hawar Daun Bakteri)',
    1: 'Bacterial Leaf Streak (Garis Daun Bakteri)',
    2: 'Bacterial Panicle Blight (Hawar Malai Bakteri)',
    3: 'Blast (Blas)',
    4: 'Brown Spot (Bercak Cokelat)',
    5: 'Dead Heart (Ulat Penggerek Batang)',
    6: 'Downy Mildew (Embun Bulu)',
    7: 'Hispa (Hama Hispa)',
    8: 'Normal (Daun Sehat)',
    9: 'Tungro (Virus Tungro)',
}

info_kelas = {
    0: ("Bakteri",
        "Disebabkan bakteri Xanthomonas. Gejala awal berupa garis basah kekuningan dari tepi daun yang kemudian mengering.",
        ["Gunakan varietas tahan dan benih sehat.",
         "Hindari pupuk nitrogen berlebih dan genangan air terus-menerus.",
         "Bersihkan sisa tanaman dan gulma di sekitar lahan."]),
    1: ("Bakteri",
        "Ditandai garis sempit berair di antara tulang daun yang lama-lama berubah cokelat kekuningan.",
        ["Gunakan benih bebas penyakit.",
         "Atur pemupukan agar seimbang dan jaga kebersihan lahan.",
         "Konsultasikan pilihan bakterisida dengan penyuluh pertanian."]),
    2: ("Bakteri",
        "Menyerang malai sehingga bulir berubah warna dan banyak yang hampa.",
        ["Gunakan benih sehat dan lakukan perlakuan benih.",
         "Hindari pupuk nitrogen berlebih menjelang pembungaan.",
         "Pantau lahan secara rutin saat fase berbunga."]),
    3: ("Jamur",
        "Bercak berbentuk belah ketupat dengan pusat abu-abu dan tepi cokelat. Dapat menyerang daun maupun leher malai.",
        ["Tanam varietas yang tahan blas.",
         "Atur jarak tanam dan berikan nitrogen secara bertahap.",
         "Gunakan fungisida sesuai anjuran penyuluh bila serangan meluas."]),
    4: ("Jamur",
        "Bercak oval cokelat pada daun, sering muncul pada tanaman yang kekurangan hara.",
        ["Perbaiki kesuburan tanah, terutama kalium dan unsur mikro.",
         "Gunakan benih sehat dan atur pengairan.",
         "Gunakan fungisida sesuai anjuran bila diperlukan."]),
    5: ("Hama",
        "Titik tumbuh anakan muda mati akibat gerekan larva penggerek batang, sehingga anakan mudah dicabut.",
        ["Tanam serempak dan pantau kelompok telur.",
         "Musnahkan tunggul serta sisa tanaman setelah panen.",
         "Gunakan insektisida hanya bila serangan melewati ambang pengendalian."]),
    6: ("Jamur",
        "Daun tampak pucat atau kekuningan dan pertumbuhan tanaman cenderung kerdil.",
        ["Perbaiki drainase dan hindari genangan.",
         "Bersihkan gulma yang menjadi inang penyakit.",
         "Konsultasikan penanganan lanjutan dengan penyuluh setempat."]),
    7: ("Hama",
        "Kumbang kecil yang meninggalkan goresan putih memanjang sejajar tulang daun.",
        ["Bersihkan gulma di pematang dan sekitar lahan.",
         "Potong ujung daun bibit saat pindah tanam bila ditemukan telur.",
         "Gunakan insektisida sesuai anjuran bila populasi tinggi."]),
    8: ("Sehat",
        "Daun tampak normal dan tidak menunjukkan gejala penyakit utama.",
        ["Pertahankan perawatan berkala.",
         "Jaga pengairan dan pemupukan agar tetap seimbang.",
         "Tetap pantau tanaman secara rutin."]),
    9: ("Virus",
        "Ditularkan wereng hijau. Daun menguning hingga oranye dan tanaman tumbuh kerdil.",
        ["Cabut dan benamkan tanaman yang bergejala.",
         "Kendalikan wereng hijau dan tanam serempak.",
         "Gunakan varietas tahan tungro."]),
}

warna_jenis = {"Bakteri": "#b4492f", "Jamur": "#c98a1b", "Hama": "#7a5aa6",
               "Virus": "#2f6fa8", "Sehat": "#2f8f4e"}


@st.dialog("File gambar belum dimasukkan")
def popup_belum_ada_file():
    st.write(
        "Unggah foto daun padi (format **JPG, JPEG, atau PNG**) terlebih dahulu, "
        "lalu tekan tombol cek klasifikasi."
    )
    if st.button("Mengerti", use_container_width=True):
        st.rerun()


@st.cache_resource
def load_my_model():
    return tf.keras.models.load_model('models/model_penyakit_padi.keras')


model = None
try:
    model = load_my_model()
except Exception as e:
    st.error(f"Gagal memuat model: {e}")

st.markdown(
    '<div class="topbar"><div class="brand"><div class="brand-mark">'
    + svg(ICON_LEAF, 20, "#ffffff", 2)
    + '</div><span class="brand-name">PaddyCare AI</span></div>'
    '<span class="topbar-note">Deteksi penyakit tanaman padi dari foto daun</span></div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero">'
    '<div class="hero-leaf">' + svg(ICON_LEAF, 260, "#ffffff", 1) + '</div>'
    '<h1>Kenali penyakit padi sejak gejala pertama</h1>'
    '<p>Unggah satu foto daun padi. Sistem akan mengenali kondisi tanaman, '
    'menampilkan tingkat keyakinan, dan memberi saran penanganan awal.</p>'
    '<div class="hero-stats">'
    '<div class="hero-stat"><b>10</b><span>kondisi dikenali</span></div>'
    '<div class="hero-stat"><b>3</b><span>prediksi teratas</span></div>'
    '<div class="hero-stat"><b>1 foto</b><span>cukup untuk diperiksa</span></div>'
    '</div></div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="sec"><h2>Mulai pemeriksaan</h2>'
    '<p>Pilih foto daun yang jelas, lalu jalankan klasifikasi.</p></div>',
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader(
    "Unggah foto daun padi",
    type=["jpg", "jpeg", "png"],
    label_visibility="collapsed",
)

cek_klasifikasi = st.button("Cek Hasil Klasifikasi", use_container_width=True)

if cek_klasifikasi:
    if uploaded_file is None:
        popup_belum_ada_file()
    elif model is not None:
        st.markdown('<div class="sec"><h2>Hasil analisis</h2></div>', unsafe_allow_html=True)
        col1, col2 = st.columns([1, 1.25], gap="large")

        image_pil = Image.open(uploaded_file).convert("RGB")
        with col1:
            st.image(image_pil, caption="Foto daun yang dianalisis", use_container_width=True)

        with st.spinner("Sedang menganalisis gambar..."):
            img_resized = image_pil.resize((256, 256))
            img_array = image.img_to_array(img_resized)
            img_array = np.expand_dims(img_array, axis=0) / 255.0
            predictions = model.predict(img_array, verbose=0)[0]

        idx = int(np.argmax(predictions))
        confidence = float(predictions[idx] * 100)
        label = class_mapping[idx]
        jenis, ringkasan, penanganan = info_kelas[idx]
        sehat = idx == 8

        top3 = np.argsort(predictions)[::-1][:3]
        alt_html = ""
        for i in top3:
            p = float(predictions[i] * 100)
            alt_html += (
                f'<div class="alt-row"><span class="nm">{class_mapping[int(i)].split(" (")[0]}</span>'
                f'<span class="bar"><div style="width:{p:.1f}%"></div></span>'
                f'<span class="pc">{p:.1f}%</span></div>'
            )

        status = "Daun sehat" if sehat else ("Terdeteksi " + jenis.lower() if jenis != "Hama" else "Terdeteksi serangan hama")
        kelas_css = "result ok" if sehat else "result"
        lis = "".join(f"<li>{t}</li>" for t in penanganan)

        with col2:
            st.markdown(
                f'<div class="{kelas_css}">'
                f'<span class="badge">{status}</span>'
                f'<h3>{label}</h3>'
                f'<p>{ringkasan}</p>'
                f'<div class="meter-head"><span>Tingkat keyakinan</span><b>{confidence:.1f}%</b></div>'
                f'<div class="meter"><div style="width:{confidence:.1f}%"></div></div>'
                f'<div class="panel-title" style="margin-top:18px;">Prediksi teratas</div>{alt_html}'
                f'</div>',
                unsafe_allow_html=True,
            )

        if confidence < 60:
            st.markdown(
                '<div class="lowconf">Tingkat keyakinan masih rendah. Coba unggah foto yang lebih dekat, '
                'terang, dan fokus pada bagian daun yang bergejala.</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            f'<div class="rec"><div class="panel-title">Rekomendasi penanganan</div><ul>{lis}</ul></div>',
            unsafe_allow_html=True,
        )

st.markdown(
    '<div class="sec"><h2>Fitur utama</h2>'
    '<p>Alat bantu cepat untuk pemantauan kesehatan tanaman di lapangan.</p></div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="grid">'
    '<div class="feat"><div class="feat-ic">' + svg(ICON_LEAF) + '</div><div>'
    '<h4>Deteksi 10 kondisi daun</h4>'
    '<p>Mengenali penyakit bakteri, jamur, virus, serangan hama, dan daun sehat.</p></div></div>'
    '<div class="feat"><div class="feat-ic">' + svg(ICON_BARS) + '</div><div>'
    '<h4>Tingkat keyakinan</h4>'
    '<p>Setiap hasil disertai persentase keyakinan dan tiga prediksi teratas.</p></div></div>'
    '<div class="feat"><div class="feat-ic">' + svg(ICON_CLIP) + '</div><div>'
    '<h4>Saran penanganan awal</h4>'
    '<p>Langkah yang bisa dilakukan sesuai jenis penyakit atau hama yang terdeteksi.</p></div></div>'
    '<div class="feat"><div class="feat-ic">' + svg(ICON_CAM) + '</div><div>'
    '<h4>Cukup dari foto</h4>'
    '<p>Tidak perlu alat khusus. Foto dari kamera ponsel sudah dapat dianalisis.</p></div></div>'
    '</div>',
    unsafe_allow_html=True,
)

chips = ""
for k, nama in class_mapping.items():
    jenis_k = info_kelas[k][0]
    nm = nama.split(" (")[0]
    chips += (
        f'<span class="chip"><i style="background:{warna_jenis[jenis_k]}"></i>{nm}'
        f'<small>{jenis_k}</small></span>'
    )
st.markdown(
    '<div class="sec"><h2>Kondisi yang dapat dikenali</h2>'
    '<p>Dikelompokkan menurut jenis penyebabnya.</p></div>'
    f'<div class="chips">{chips}</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="sec"><h2>Cara menggunakan</h2></div>'
    '<div class="steps">'
    '<div class="step"><div class="n">1</div><h4>Unggah foto</h4>'
    '<p>Pilih foto daun padi dari galeri atau kamera.</p></div>'
    '<div class="step"><div class="n">2</div><h4>Jalankan klasifikasi</h4>'
    '<p>Tekan tombol Cek Hasil Klasifikasi dan tunggu analisis selesai.</p></div>'
    '<div class="step"><div class="n">3</div><h4>Baca hasil</h4>'
    '<p>Lihat jenis kondisi, tingkat keyakinan, dan saran penanganan.</p></div>'
    '</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="sec"><h2>Tips mengambil foto</h2></div>'
    '<div class="tips"><ul>'
    '<li>Ambil foto di tempat yang cukup terang, hindari bayangan tebal.</li>'
    '<li>Fokuskan pada satu helai daun yang bergejala.</li>'
    '<li>Dekatkan kamera hingga bercak atau pola kerusakan terlihat jelas.</li>'
    '<li>Gunakan latar sederhana dan hindari foto yang buram.</li>'
    '</ul></div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="disclaimer">Hasil klasifikasi bersifat alat bantu dan tidak menggantikan pemeriksaan langsung. '
    'Untuk keputusan pengendalian seperti pemakaian pestisida, konsultasikan dengan penyuluh pertanian setempat.</div>'
    '<div class="foot">PaddyCare AI</div>',
    unsafe_allow_html=True,
)
