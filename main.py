import streamlit as st
import time
import random

# Page config
st.set_page_config(
    page_title="Happy Birthday Sayang ❤️",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with elegant tosca-pink fusion
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Poppins:wght@300;400;500;600&family=Cormorant+Garamond:wght@300;400;600&display=swap');
    
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stButton button {border: none !important; box-shadow: none !important;}
    
    /* Elegant gradient background - tosca to soft pink/yellow */
    .stApp {
        background: linear-gradient(135deg, 
            #0d3d56 0%, 
            #159895 25%, 
            #57ccc4 50%, 
            #ffb3ba 75%, 
            #fff4e6 100%);
        background-size: 400% 400%;
        animation: elegantFlow 25s ease infinite;
    }
    
    @keyframes elegantFlow {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* Subtle floating elements */
    .heart-float {
        position: fixed;
        font-size: 20px;
        animation: gentleFloat 12s ease-in-out infinite;
        opacity: 0;
        z-index: 0;
    }
    
    @keyframes gentleFloat {
        0% {
            transform: translateY(100vh) translateX(0) rotate(0deg);
            opacity: 0;
        }
        15% { opacity: 0.4; }
        85% { opacity: 0.4; }
        100% {
            transform: translateY(-100vh) translateX(30px) rotate(180deg);
            opacity: 0;
        }
    }
    
    /* Refined card with elegant glassmorphism */
    .main-card {
        background: linear-gradient(135deg, 
            rgba(255, 255, 255, 0.15) 0%,
            rgba(255, 255, 255, 0.1) 100%);
        backdrop-filter: blur(25px) saturate(120%);
        border: 1.5px solid rgba(255, 255, 255, 0.3);
        border-radius: 30px;
        padding: 70px 50px;
        box-shadow: 0 20px 60px rgba(21, 152, 149, 0.25),
                    0 10px 30px rgba(255, 179, 186, 0.2),
                    inset 0 1px 0 rgba(255, 255, 255, 0.4);
        margin: 50px auto;
        max-width: 800px;
        position: relative;
        overflow: hidden;
        animation: cardBreath 6s ease-in-out infinite;
    }
    
    @keyframes cardBreath {
        0%, 100% { 
            transform: translateY(0) scale(1);
            box-shadow: 0 20px 60px rgba(21, 152, 149, 0.25),
                        0 10px 30px rgba(255, 179, 186, 0.2),
                        inset 0 1px 0 rgba(255, 255, 255, 0.4);
        }
        50% { 
            transform: translateY(-8px) scale(1.01);
            box-shadow: 0 30px 80px rgba(21, 152, 149, 0.35),
                        0 15px 40px rgba(255, 179, 186, 0.3),
                        inset 0 1px 0 rgba(255, 255, 255, 0.5);
        }
    }
    
    /* Subtle shimmer effect */
    .main-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(255, 255, 255, 0.1),
            transparent
        );
        animation: shimmer 8s linear infinite;
        opacity: 0.5;
    }
    
    @keyframes shimmer {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    /* Elegant text styling */
    .message-text {
        font-size: 3.2rem;
        font-family: 'Cormorant Garamond', serif;
        font-weight: 600;
        background: linear-gradient(135deg, 
            #57ccc4 0%, 
            #7ae7df 30%, 
            #ffb3ba 60%, 
            #ffd4a3 100%);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        line-height: 1.3;
        margin-bottom: 25px;
        animation: subtleGradient 8s ease-in-out infinite,
                   fadeInScale 1.2s cubic-bezier(0.34, 1.56, 0.64, 1);
        position: relative;
        z-index: 1;
        letter-spacing: 1px;
    }
    
    @keyframes subtleGradient {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    @keyframes fadeInScale {
        0% {
            opacity: 0;
            transform: scale(0.9) translateY(-20px);
        }
        100% {
            opacity: 1;
            transform: scale(1) translateY(0);
        }
    }
    
    .message-subtitle {
        font-size: 1.5rem;
        color: rgba(255, 255, 255, 0.9);
        text-align: center;
        font-family: 'Poppins', sans-serif;
        font-weight: 300;
        animation: fadeInSlide 1.2s ease-out 0.3s backwards;
        position: relative;
        z-index: 1;
        text-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
        letter-spacing: 0.5px;
    }
    
    @keyframes fadeInSlide {
        0% {
            opacity: 0;
            transform: translateY(20px);
        }
        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Elegant next button - subtle and classy */
    .stButton button {
        background: linear-gradient(135deg, 
            rgba(87, 204, 196, 0.9) 0%,
            rgba(255, 179, 186, 0.8) 50%,
            rgba(255, 212, 163, 0.9) 100%) !important;
        backdrop-filter: blur(10px) !important;
        color: white !important;
        font-size: 1.1rem !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 500 !important;
        padding: 16px 45px !important;
        border-radius: 50px !important;
        border: 1.5px solid rgba(255, 255, 255, 0.4) !important;
        animation: gentlePulse 3s ease-in-out infinite !important;
        box-shadow: 0 8px 25px rgba(21, 152, 149, 0.3),
                    0 4px 15px rgba(255, 179, 186, 0.25),
                    inset 0 1px 0 rgba(255, 255, 255, 0.3) !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
        cursor: pointer !important;
        position: relative !important;
        z-index: 10 !important;
        letter-spacing: 1px !important;
        text-transform: uppercase !important;
        font-size: 0.95rem !important;
    }
    
    .stButton button:hover {
        transform: translateY(-3px) scale(1.03) !important;
        box-shadow: 0 12px 35px rgba(21, 152, 149, 0.4),
                    0 6px 20px rgba(255, 179, 186, 0.35),
                    inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
        background: linear-gradient(135deg, 
            rgba(87, 204, 196, 1) 0%,
            rgba(255, 179, 186, 0.95) 50%,
            rgba(255, 212, 163, 1) 100%) !important;
    }
    
    .stButton button:active {
        transform: translateY(-1px) scale(1.01) !important;
    }
    
    @keyframes gentlePulse {
        0%, 100% { 
            box-shadow: 0 8px 25px rgba(21, 152, 149, 0.3),
                        0 4px 15px rgba(255, 179, 186, 0.25),
                        inset 0 1px 0 rgba(255, 255, 255, 0.3);
        }
        50% { 
            box-shadow: 0 10px 30px rgba(21, 152, 149, 0.4),
                        0 5px 18px rgba(255, 179, 186, 0.35),
                        inset 0 1px 0 rgba(255, 255, 255, 0.4);
        }
    }
    
    /* Refined progress dots */
    .progress-container {
        display: flex;
        justify-content: center;
        gap: 10px;
        margin-bottom: 35px;
        position: relative;
        z-index: 1;
    }
    
    .progress-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.25);
        border: 1px solid rgba(255, 255, 255, 0.2);
        transition: all 0.5s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
    }
    
    .progress-dot.active {
        background: linear-gradient(135deg, #57ccc4, #ffb3ba);
        width: 40px;
        border-radius: 4px;
        box-shadow: 0 0 15px rgba(87, 204, 196, 0.5),
                    0 0 8px rgba(255, 179, 186, 0.4);
        border: 1px solid rgba(255, 255, 255, 0.4);
    }
    
    .progress-dot.passed {
        background: linear-gradient(135deg, #57ccc4, #7ae7df);
        box-shadow: 0 0 8px rgba(87, 204, 196, 0.4);
        transform: scale(1.2);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }
    
    /* Instruction text - elegant */
    .instruction {
        text-align: center;
        color: rgba(255, 255, 255, 0.85);
        font-size: 0.95rem;
        font-family: 'Poppins', sans-serif;
        font-weight: 400;
        margin-top: 25px;
        position: relative;
        z-index: 1;
        text-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
        letter-spacing: 0.5px;
        animation: subtleFade 3s ease-in-out infinite;
    }
    
    @keyframes subtleFade {
        0%, 100% { opacity: 0.85; }
        50% { opacity: 1; }
    }
    
    /* Step counter - minimalist */
    .step-counter {
        text-align: center;
        color: rgba(255, 255, 255, 0.7);
        font-size: 0.85rem;
        font-family: 'Poppins', sans-serif;
        font-weight: 300;
        margin-top: 20px;
        position: relative;
        z-index: 1;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    
    /* WhatsApp button - elegant style */
    .whatsapp-btn {
        background: linear-gradient(135deg, #25D366, #20BA5A) !important;
        color: white !important;
        font-size: 1rem !important;
        font-family: 'Poppins', sans-serif !important;
        font-weight: 500 !important;
        padding: 18px 45px !important;
        border-radius: 50px !important;
        border: 1.5px solid rgba(255, 255, 255, 0.3) !important;
        box-shadow: 0 10px 30px rgba(37, 211, 102, 0.3) !important;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
        animation: subtleBob 3s ease-in-out infinite !important;
        letter-spacing: 0.5px !important;
    }
    
    .whatsapp-btn:hover {
        transform: translateY(-3px) scale(1.03) !important;
        box-shadow: 0 15px 40px rgba(37, 211, 102, 0.45) !important;
    }
    
    @keyframes subtleBob {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-5px); }
    }
    
    /* Final message - elegant */
    .final-message {
        font-size: 2.2rem;
        font-family: 'Cormorant Garamond', serif;
        font-weight: 600;
        background: linear-gradient(135deg, #57ccc4, #ffb3ba, #ffd4a3);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin: 35px 0;
        animation: gentleGlow 4s ease-in-out infinite;
        letter-spacing: 1px;
    }
    
    @keyframes gentleGlow {
        0%, 100% { 
            filter: drop-shadow(0 0 15px rgba(87, 204, 196, 0.4));
            transform: scale(1);
        }
        50% { 
            filter: drop-shadow(0 0 25px rgba(255, 179, 186, 0.5));
            transform: scale(1.02);
        }
    }
    
    /* Music info - minimalist */
    .music-info {
        text-align: center;
        color: rgba(255, 255, 255, 0.6);
        font-size: 0.8rem;
        font-family: 'Poppins', sans-serif;
        font-weight: 300;
        margin-top: 15px;
        letter-spacing: 1px;
    }
</style>
""", unsafe_allow_html=True)

# Subtle floating elements - not overwhelming
hearts = ['✨', '💫', '⭐', '🌸', '🦋']
heart_positions = []
for i in range(12):
    heart = random.choice(hearts)
    left = random.randint(5, 95)
    delay = random.uniform(0, 10)
    duration = random.uniform(12, 18)
    heart_positions.append(f'<div class="heart-float" style="left: {left}%; animation-delay: {delay}s; animation-duration: {duration}s;">{heart}</div>')

st.markdown(''.join(heart_positions), unsafe_allow_html=True)

# Initialize session state
if 'step' not in st.session_state:
    st.session_state.step = 0
if 'music_started' not in st.session_state:
    st.session_state.music_started = False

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
        "subtitle": "Aku ga pernah memaksa siapa pun untuk memeluk jiwaku, tapi percayalah segimana kamu salah dan jauh bertindak, aku selalu memelukk kamu berikut dengan semua kesalahan mu 🤲, sebab cinta seperti halnya agama—tiada paksaan di dalamnya ✨. Aku belajar bahwa cinta, seperti iman, tak pernah tumbuh dari paksaan 🤍, dan aku menghormatimu dengan caraku sendiri 🍃"
    },
    {
        "text": "Hatiku ingin kamu hanya pilih aku 💔",
        "subtitle": "Kini aku tak ingin membuang penyesalan, tidak pula terlarut dalam syukur yang kosong 🌫️. Aku ingin keduanya berdamai dalam diriku—seperti langit dan bumi 🌌, seperti laut dan angin 🌊🌬️. Penyesalan mengajarkanku tentang batas 🪞, syukur mengajarkanku tentang harapan 🌤️. Yang satu membuatku lebih hati-hati, yang lain membuatku tetap mampu mengalah dan melangkah 🚶‍♀️. Aku mau kamu belajar bahwa menjadi manusia bukan tentang tak pernah salah, tetapi tentang bagaimana kita berdiri lagi setelah jatuh 🤍, dan tetap punya hati untuk mencintai meski pernah tersakiti 💔. Jika ada satu hal yang ingin kutanamkan hari ini, itu adalah keyakinan bahwa tak ada kata terlambat untuk menjadi lebih baik 🌱, untuk meminta maaf, untuk memulai lagi, untuk mencintaimu lebih dalam dan bersyukur memilikimu lebih sering ✨. Tapi cintaku memilih tidak memaksamu, meski perihnya harus aku tanggung sendiri 🌫️"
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
        "subtitle": "Usia 28 bukan titik berhenti ✨. Ia adalah tempat istirahat sesaat sebelum kamu berjalan lebih jauh lagi 🚶‍♂️, tempat di mana kamu bisa memulai hidup dengan kesadaran baru 🌱—bahwa hidup bukan tentang menghapus masa lalu, tetapi tentang menerima luka dan cinta sebagai bagian dari masa depan yang sedang dibentuk 🌌"
    },
    {
        "text": "Di atas bumi dan di bawah langit yang sama 🌍",
        "subtitle": "Tak ada yang sepantasnya dicari atau ditolak mati-matian 🌫️ semua hanya singgah, memberi makna ✨. Maka rasa sakit yang kamu beri aku terima 🤍, bersama seluruh bahagia yang pernah kamu titipkan di hidupku 💞, tanpa aku ingkari. Dan jika hari ini aku memilih diam 🕊️, bukan karena cintaku habis, tapi karena cintaku memilih tenang agar tak saling menghancurkan 🌙"
    },
    {
        "text": "Selamat ulang tahun sayangkuuuuu 🎂🤍",
        "subtitle": "Kalaulah tak pernah ada hadiah yang sampai ke kamu dariku 🎁, itu artinya cintaku belum habiiisss ✨, sebab hadiah paling natural dan tulus adalah cinta yang tak pernah diwujudkan dengan barang apa pun 🤍. Semoga hatimu pulang ke tempat yang paling jujur bagimu 🌙. Dan jika suatu hari kamu mengingatku… ingatlah aku mencintaimu tanpa paksaan, tanpa dendam, dan tanpa syarat 🕊️"
    }
];



# Background music
if not st.session_state.music_started and st.session_state.step > 0:
    st.session_state.music_started = True

if st.session_state.music_started:
    st.markdown("""
    <iframe width="0" height="0" 
            src="https://www.youtube.com/embed/m0RxZdVeEd0?autoplay=1&loop=1&playlist=m0RxZdVeEd0" 
            frameborder="0" allow="autoplay; encrypted-media" allowfullscreen>
    </iframe>
    <div class="music-info">♪ now playing: mangu - orchestra</div>
    """, unsafe_allow_html=True)

# Progress dots
dots_html = '<div class="progress-container">'
for i in range(len(messages)):
    if i == st.session_state.step:
        dots_html += '<div class="progress-dot active"></div>'
    elif i < st.session_state.step:
        dots_html += '<div class="progress-dot passed"></div>'
    else:
        dots_html += '<div class="progress-dot"></div>'
dots_html += '</div>'
st.markdown(dots_html, unsafe_allow_html=True)

# Main card
current_message = messages[st.session_state.step]

st.markdown(f"""
<div class="main-card">
    <div class="message-text">{current_message['text']}</div>
    <div class="message-subtitle">{current_message['subtitle']}</div>
</div>
""", unsafe_allow_html=True)

# Elegant next button or WhatsApp button
if st.session_state.step < len(messages) - 1:
    # Different button labels for variety
    button_labels = [
        "Lanjutkan →",
        "Next →",
        "Selanjutnya →",
        "Continue →",
        "Lebih Lanjut →",
        "Lanjut →",
        "Next Message →",
        "Teruskan →",
        "Lanjut Cerita →",
        "Lagi"
]

    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button(button_labels[st.session_state.step], key=f"next_{st.session_state.step}"):
            st.session_state.step += 1
            time.sleep(0.15)
            st.rerun()
    
    # Varied instructions
    instructions = [
        "Klik untuk membuka pesan berikutnya",
        "Tap untuk melanjutkan cerita kita",
        "Lanjutkan perjalanan cinta kita",
        "Ada lagi pesan untukmu",
        "Masih ada yang ingin kusampaikan",
        "Satu lagi ya sayang",
        "Pesan terakhir menantimu",
        "lagi ya",
        "Daaahh"
    ]
    st.markdown(f'<p class="instruction">{instructions[st.session_state.step]}</p>', unsafe_allow_html=True)
else:
    # Final message
    st.markdown('<p class="final-message">🎂 Happy Birthday My Love 🎂</p>', unsafe_allow_html=True)
    
    # WhatsApp reply button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        phone_number = "6281262507964"
        message = "Terima kasih sayang untuk ucapan ulang tahunnya! I love you too! 💖"
        wa_link = f"https://wa.me/{phone_number}?text={message.replace(' ', '%20')}"
        
        st.markdown(f"""
        <a href="{wa_link}" target="_blank" style="text-decoration: none;">
            <button class="whatsapp-btn" style="border: none; cursor: pointer; width: 100%;">
                💬 Balas ke Pacar Tersayang
            </button>
        </a>
        """, unsafe_allow_html=True)
    
    st.markdown('<p class="instruction">Klik untuk kirim balasan via WhatsApp</p>', unsafe_allow_html=True)

# Step counter
st.markdown(f'<div style="text-align: center;"><span class="step-counter">{st.session_state.step + 1} of {len(messages)}</span></div>', unsafe_allow_html=True)