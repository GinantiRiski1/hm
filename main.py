import streamlit as st
import time
import random

st.set_page_config(
    page_title="Happy Birthday Sayang ❤️",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,400&family=Nunito:wght@300;400;500;600&display=swap');

#MainMenu, footer, header { visibility: hidden; }

/* ── Background ── */
.stApp {
    background:
        radial-gradient(ellipse at 15% 15%, rgba(21,152,149,0.45) 0%, transparent 55%),
        radial-gradient(ellipse at 85% 85%, rgba(255,100,130,0.35) 0%, transparent 55%),
        radial-gradient(ellipse at 50% 50%, #0d2137 0%, #080e1a 100%);
    min-height: 100dvh;
}

/* ── Remove Streamlit default spacing ── */
.block-container {
    padding: 0 12px 24px !important;
    max-width: 480px !important;
    margin: 0 auto !important;
}

/* ── Floating hearts ── */
.heart-float {
    position: fixed;
    font-size: 16px;
    animation: gentleFloat linear infinite;
    opacity: 0;
    z-index: 0;
    pointer-events: none;
}
@keyframes gentleFloat {
    0%   { transform: translateY(105vh); opacity: 0; }
    10%  { opacity: 0.35; }
    90%  { opacity: 0.25; }
    100% { transform: translateY(-10vh); opacity: 0; }
}

/* ── Progress dots ── */
.progress-container {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 8px;
    padding: 20px 0 8px;
}
.progress-dot {
    height: 5px;
    border-radius: 100px;
    background: rgba(255,255,255,0.18);
    transition: all 0.5s ease;
    flex-shrink: 0;
}
.progress-dot.active { width: 28px; background: linear-gradient(90deg, #a8eddf, #f4b8c8); }
.progress-dot.passed { width: 5px;  background: rgba(164,232,220,0.55); }
.progress-dot.todo   { width: 5px; }

/* ── Main card ── */
.main-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.07), rgba(255,255,255,0.03));
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 24px;
    padding: 32px 24px 28px;
    margin: 8px 0 16px;
    position: relative;
    overflow: hidden;
}
.main-card::before {
    content: '';
    position: absolute;
    inset: 0;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(255,182,193,0.06) 0%, transparent 50%, rgba(100,200,200,0.04) 100%);
    pointer-events: none;
}

/* ── Message title ── */
.message-text {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(1.5rem, 5.5vw, 1.9rem);
    font-weight: 600;
    line-height: 1.3;
    background: linear-gradient(135deg, #a8eddf 0%, #f4b8c8 60%, #ffe0a0 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    margin-bottom: 16px;
    position: relative;
    z-index: 1;
    animation: fadeUp 0.6s ease forwards;
}

/* ── Divider ── */
.msg-divider {
    width: 36px;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.22), transparent);
    margin: 0 auto 16px;
}

/* ── Message body ── */
.message-subtitle {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(0.95rem, 3.8vw, 1.12rem);
    font-weight: 300;
    line-height: 1.8;
    color: rgba(255,255,255,0.72);
    text-align: center;
    position: relative;
    z-index: 1;
    animation: fadeUp 0.6s ease 0.12s backwards;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: none; }
}

/* ── Next button ── */
.stButton > button {
    width: 100% !important;
    padding: 15px !important;
    border-radius: 100px !important;
    border: none !important;
    background: linear-gradient(135deg, rgba(168,237,223,0.9), rgba(244,184,200,0.9)) !important;
    color: #1a1a2e !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    letter-spacing: 2.5px !important;
    text-transform: uppercase !important;
    box-shadow: none !important;
    transition: opacity 0.2s, transform 0.2s !important;
    cursor: pointer !important;
    margin-top: 4px !important;
}
.stButton > button:hover  { opacity: 0.9  !important; }
.stButton > button:active { transform: scale(0.97) !important; opacity: 0.85 !important; }

/* ── Instruction ── */
.instruction {
    text-align: center;
    color: rgba(255,255,255,0.28);
    font-size: 11px;
    font-family: 'Nunito', sans-serif;
    letter-spacing: 0.5px;
    margin-top: 8px;
}

/* ── Step counter ── */
.step-counter {
    display: block;
    text-align: center;
    color: rgba(255,255,255,0.25);
    font-size: 10px;
    font-family: 'Nunito', sans-serif;
    font-weight: 400;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin-top: 10px;
}

/* ── Final headline ── */
.final-message {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(1.6rem, 6vw, 2rem);
    font-weight: 600;
    font-style: italic;
    background: linear-gradient(135deg, #a8eddf, #f4b8c8, #ffe0a0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    margin: 8px 0 18px;
}

/* ── WhatsApp button ── */
.wa-custom-btn {
    display: block;
    width: 100%;
    padding: 15px;
    border-radius: 100px;
    border: none;
    background: linear-gradient(135deg, #25d366, #1aaa51);
    color: #fff;
    font-family: 'Nunito', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    text-align: center;
    text-decoration: none;
    cursor: pointer;
    box-sizing: border-box;
    margin-top: 4px;
}

/* ── Music info ── */
.music-info {
    text-align: center;
    color: rgba(255,255,255,0.2);
    font-size: 10px;
    font-family: 'Nunito', sans-serif;
    letter-spacing: 1.5px;
    margin-top: 18px;
}
</style>
""", unsafe_allow_html=True)

# ── Floating hearts ──────────────────────────────────────────────────────────
hearts = ['✨', '💫', '🌸', '🤍', '🦋']
hearts_html = ''
for _ in range(10):
    h = random.choice(hearts)
    left = random.randint(3, 97)
    delay = random.uniform(0, 12)
    dur = random.uniform(14, 22)
    hearts_html += f'<div class="heart-float" style="left:{left}%;animation-delay:{delay:.1f}s;animation-duration:{dur:.1f}s">{h}</div>'
st.markdown(hearts_html, unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'music_started' not in st.session_state:
    st.session_state.music_started = False

# ── Messages ──────────────────────────────────────────────────────────────────
messages = [
    {
        "text": "Happy 28th Birthday Sayangkuuuu, Cintakuuuu 🎂✨",
        "subtitle": "Untuk kamu yang pernah aku pilih dengan sepenuh hati 💞, dan masih aku doakan dalam diam 🤍🌙"
    },
    {
        "text": "Rasa ini… 💭",
        "subtitle": "Aku sayang banget ke kamuuu 💔➡️❤️, manusia pertama yang pernah aku pilih dengan semua harga diri yang aku lukai 🥀, prinsip yang aku lupakan 🌫️, dan ketulusan yang selalu aku usaha dan pertahankan ✨. Kalau lah ada sejuta manusia yang menyayangi kamu 🌍, pasti salah satunya aku 🤍. Dan kalau hanya dua orang yang menyayangi kamu 🤝, pasti aku salah satunya. Jika hanya tinggal satu orang yang menyayangi kamu 🕯️, itu pasti aku. Dan jika tak ada lagi yang menyayangi kamu… berarti aku sudah tiada. Aku menyayangimu dengan seluruh sakit dan tingkah yang pernah kamu beri 🌊"
    },
    {
        "text": "Di usia ini aku datang bukan untuk menahanmu 🌱",
        "subtitle": "Aku ga pernah memaksa siapa pun untuk memeluk jiwaku, tapi percayalah segimana kamu salah dan jauh bertindak, aku selalu memeluk kamu berikut dengan semua kesalahanmu 🤲, sebab cinta seperti halnya agama—tiada paksaan di dalamnya ✨. Aku belajar bahwa cinta, seperti iman, tak pernah tumbuh dari paksaan 🤍, dan aku menghormatimu dengan caraku sendiri 🍃"
    },
    {
        "text": "Hatiku ingin kamu hanya pilih aku 💔",
        "subtitle": "Kini aku tak ingin membuang penyesalan, tidak pula terlarut dalam syukur yang kosong 🌫️. Aku ingin keduanya berdamai dalam diriku—seperti langit dan bumi 🌌, seperti laut dan angin 🌊🌬️. Penyesalan mengajarkanku tentang batas 🪞, syukur mengajarkanku tentang harapan 🌤️. Yang satu membuatku lebih hati-hati, yang lain membuatku tetap mampu mengalah dan melangkah 🚶‍♀️. Menjadi manusia bukan tentang tak pernah salah, tetapi tentang bagaimana kita berdiri lagi setelah jatuh 🤍, dan tetap punya hati untuk mencintai meski pernah tersakiti 💔. Tak ada kata terlambat untuk menjadi lebih baik 🌱. Tapi cintaku memilih tidak memaksamu, meski perihnya harus aku tanggung sendiri 🌫️"
    },
    {
        "text": "Kini aku berdamai 🌗",
        "subtitle": "Dengan penyesalan yang mengajariku tentang batas 🪶, dan syukur yang diam-diam menahanku agar tetap punya harapan 🌊🌬️. Syukur membuatku tetap berani mengalah dan melangkah 🤍—keduanya menjagaku agar tetap manusia 🌙"
    },
    {
        "text": "Aku jatuh. Aku terluka 💔",
        "subtitle": "Namun aku tetap memilih punya hati untuk mencintai ❤️‍🩹, meski bekasnya masih terasa 🥀. Aku belajar bahwa menjadi manusia bukan tentang tak pernah salah, tapi tentang berdiri lagi setelah runtuh 🌾, dan tetap lembut meski pernah disakiti 🤍"
    },
    {
        "text": "Usia 28 bukan akhir perjalananmu 🛤️",
        "subtitle": "Ia adalah tempat istirahat sesaat sebelum kamu berjalan lebih jauh lagi 🚶‍♂️, tempat di mana kamu bisa memulai hidup dengan kesadaran baru 🌱—bahwa hidup bukan tentang menghapus masa lalu, tetapi tentang menerima luka dan cinta sebagai bagian dari masa depan yang sedang dibentuk 🌌"
    },
    {
        "text": "Di atas bumi dan di bawah langit yang sama 🌍",
        "subtitle": "Tak ada yang sepantasnya dicari atau ditolak mati-matian 🌫️, semua hanya singgah, memberi makna ✨. Maka rasa sakit yang kamu beri aku terima 🤍, bersama seluruh bahagia yang pernah kamu titipkan di hidupku 💞, tanpa aku ingkari. Dan jika hari ini aku memilih diam 🕊️, bukan karena cintaku habis, tapi karena cintaku memilih tenang agar tak saling menghancurkan 🌙"
    },
    {
        "text": "Selamat ulang tahun sayangkuuuuu 🎂🤍",
        "subtitle": "Kalaulah tak pernah ada hadiah yang sampai ke kamu dariku 🎁, itu artinya cintaku belum habiiisss ✨, sebab hadiah paling natural dan tulus adalah cinta yang tak pernah diwujudkan dengan barang apa pun 🤍. Semoga hatimu pulang ke tempat yang paling jujur bagimu 🌙. Dan jika suatu hari kamu mengingatku… ingatlah aku mencintaimu tanpa paksaan, tanpa dendam, dan tanpa syarat 🕊️"
    },
]

TOTAL = len(messages)
step  = st.session_state.step

# ── Music ─────────────────────────────────────────────────────────────────────
if not st.session_state.music_started and step > 0:
    st.session_state.music_started = True

if st.session_state.music_started:
    st.markdown("""
    <iframe width="0" height="0" style="position:fixed;left:-9999px"
            src="https://www.youtube.com/embed/m0RxZdVeEd0?autoplay=1&loop=1&playlist=m0RxZdVeEd0"
            frameborder="0" allow="autoplay; encrypted-media"></iframe>
    <div class="music-info">♪ now playing: mangu — orchestra</div>
    """, unsafe_allow_html=True)

# ── Progress dots ─────────────────────────────────────────────────────────────
dots_html = '<div class="progress-container">'
for i in range(TOTAL):
    if i == step:
        cls = 'active'
    elif i < step:
        cls = 'passed'
    else:
        cls = 'todo'
    dots_html += f'<div class="progress-dot {cls}"></div>'
dots_html += '</div>'
st.markdown(dots_html, unsafe_allow_html=True)

# ── Main card ─────────────────────────────────────────────────────────────────
msg = messages[step]
st.markdown(f"""
<div class="main-card">
    <div class="message-text">{msg['text']}</div>
    <div class="msg-divider"></div>
    <div class="message-subtitle">{msg['subtitle']}</div>
</div>
""", unsafe_allow_html=True)

# ── Buttons ───────────────────────────────────────────────────────────────────
button_labels = [
    "Lanjutkan →", "Next →", "Selanjutnya →", "Continue →",
    "Lebih Lanjut →", "Lanjut →", "Next Message →", "Teruskan →", "Lanjut Cerita →",
]
instructions = [
    "Klik untuk membuka pesan berikutnya",
    "Tap untuk melanjutkan cerita kita",
    "Lanjutkan perjalanan cinta kita",
    "Ada lagi pesan untukmu",
    "Masih ada yang ingin kusampaikan",
    "Satu lagi ya sayang",
    "Pesan terakhir menantimu",
    "lagi ya",
    "Daaahh",
]

if step < TOTAL - 1:
    if st.button(button_labels[step], key=f"next_{step}"):
        st.session_state.step += 1
        time.sleep(0.1)
        st.rerun()
    st.markdown(f'<p class="instruction">{instructions[step]}</p>', unsafe_allow_html=True)
else:
    st.markdown('<p class="final-message">🎂 Happy Birthday My Love 🎂</p>', unsafe_allow_html=True)
    phone   = "6281262507964"
    wa_text = "Terima kasih sayang untuk ucapan ulang tahunnya! I love you too! 💖"
    wa_link = f"https://wa.me/{phone}?text={wa_text.replace(' ', '%20')}"
    st.markdown(f'<a href="{wa_link}" target="_blank" class="wa-custom-btn">💬 Balas ke Aku yaa</a>', unsafe_allow_html=True)
    st.markdown('<p class="instruction">Klik untuk kirim balasan via WhatsApp</p>', unsafe_allow_html=True)

# ── Step counter ──────────────────────────────────────────────────────────────
st.markdown(f'<span class="step-counter">{step + 1} of {TOTAL}</span>', unsafe_allow_html=True)
