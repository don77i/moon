import streamlit as st
import time
import random

st.set_page_config(
    page_title="قمري 🤍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = "splash"

if "surprise" not in st.session_state:
    st.session_state.surprise = False

# ---------- CSS مع خلفية فضاء احترافية ----------
st.markdown("""
<style>
/* إزالة كل الخلفيات البيضاء */
html, body, [class*="css"]  {
    background: transparent !important;
}

/* خلفية فضائية متدرجة مع سديم */
.stApp {
    background: 
        radial-gradient(circle at 20% 30%, rgba(41, 5, 69, 0.4) 0%, transparent 40%),
        radial-gradient(circle at 80% 70%, rgba(5, 20, 69, 0.4) 0%, transparent 40%),
        radial-gradient(circle at 40% 80%, rgba(69, 5, 25, 0.3) 0%, transparent 40%),
        linear-gradient(135deg, #000428 0%, #0b0b2b 30%, #1a0b2e 70%, #000000 100%);
    height: 100vh;
    overflow-x: hidden;
    overflow-y: auto;
    position: relative;
}

/* إخفاء الهيدر */
header, footer {
    visibility: hidden;
}

/* توسيط المحتوى */
.main > div {
    padding: 0 !important;
    margin: 0 auto;
    max-width: 100%;
}

/* حاوية النجوم */
#stars-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
}

/* النجوم الكبيرة (تلمع) */
.star {
    position: absolute;
    background-color: white;
    border-radius: 50%;
    animation: twinkle var(--twinkle-duration) infinite ease-in-out;
}

/* النجوم المتوسطة */
.medium-star {
    position: absolute;
    background-color: #e6e6ff;
    border-radius: 50%;
    animation: twinkle-medium var(--twinkle-duration) infinite ease-in-out;
}

/* النجوم الصغيرة */
.small-star {
    position: absolute;
    background-color: #ccccff;
    border-radius: 50%;
    animation: twinkle-small var(--twinkle-duration) infinite ease-in-out;
}

/* نجوم بعيدة (خافتة) */
.distant-star {
    position: absolute;
    background-color: #9999cc;
    border-radius: 50%;
    animation: twinkle-distant var(--twinkle-duration) infinite ease-in-out;
}

/* النجوم المتحركة (نيازك) */
.shooting-star {
    position: absolute;
    width: 2px;
    height: 2px;
    background: linear-gradient(90deg, white, transparent);
    border-radius: 50%;
    animation: shootingStar var(--shooting-duration) linear infinite;
    opacity: 0;
}

/* تأثير التلألؤ */
@keyframes twinkle {
    0%, 100% { 
        opacity: 0.3; 
        box-shadow: 0 0 2px 0px rgba(255, 255, 255, 0.5);
    }
    50% { 
        opacity: 1; 
        box-shadow: 0 0 8px 2px rgba(255, 255, 255, 0.8),
                   0 0 20px 4px rgba(255, 215, 0, 0.3);
    }
}

@keyframes twinkle-medium {
    0%, 100% { 
        opacity: 0.2; 
        box-shadow: 0 0 1px 0px rgba(255, 255, 255, 0.3);
    }
    50% { 
        opacity: 0.8; 
        box-shadow: 0 0 4px 1px rgba(255, 255, 255, 0.5);
    }
}

@keyframes twinkle-small {
    0%, 100% { opacity: 0.1; }
    50% { opacity: 0.5; }
}

@keyframes twinkle-distant {
    0%, 100% { opacity: 0.05; }
    50% { opacity: 0.2; }
}

@keyframes shootingStar {
    0% {
        transform: translateX(0) translateY(0) rotate(45deg);
        opacity: 0;
    }
    10% {
        opacity: 1;
    }
    90% {
        opacity: 1;
    }
    100% {
        transform: translateX(100vw) translateY(100vh) rotate(45deg);
        opacity: 0;
    }
}

/* نص العنوان */
.title {
    color: white;
    text-align: center;
    font-size: clamp(26px, 5vw, 42px);
    margin-top: 20vh;
    text-shadow: 
        0 0 10px rgba(255, 255, 255, 0.5),
        0 0 20px rgba(138, 43, 226, 0.4),
        0 0 30px rgba(75, 0, 130, 0.3);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    position: relative;
    z-index: 2;
}

/* تأثير نص مضيء */
.glow-text {
    color: #fff;
    text-shadow: 
        0 0 5px #fff,
        0 0 10px #fff,
        0 0 15px #fff,
        0 0 20px #8a2be2,
        0 0 35px #8a2be2,
        0 0 40px #8a2be2,
        0 0 50px #8a2be2,
        0 0 75px #8a2be2;
    animation: textGlow 2s ease-in-out infinite alternate;
}

@keyframes textGlow {
    from {
        text-shadow: 
            0 0 5px #fff,
            0 0 10px #fff,
            0 0 15px #fff,
            0 0 20px #8a2be2,
            0 0 35px #8a2be2,
            0 0 40px #8a2be2;
    }
    to {
        text-shadow: 
            0 0 10px #fff,
            0 0 20px #fff,
            0 0 30px #fff,
            0 0 40px #8a2be2,
            0 0 70px #8a2be2,
            0 0 80px #8a2be2,
            0 0 100px #8a2be2,
            0 0 150px #8a2be2;
    }
}

/* زر */
.stButton > button {
    display: block;
    margin: 30px auto;
    font-size: 18px;
    border-radius: 25px;
    padding: 12px 40px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border: none;
    color: white;
    font-weight: bold;
    cursor: pointer;
    transition: all 0.3s ease;
    position: relative;
    z-index: 2;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
}

.center {
    text-align: center;
    position: relative;
    z-index: 2;
}

/* حاوية المحتوى */
.content-container {
    background: rgba(10, 10, 35, 0.7);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 30px;
    margin: 20px auto;
    max-width: 800px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
    position: relative;
    z-index: 2;
}

/* المفاجأة - تغطية كاملة للشاشة */
.fullscreen-surprise {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: 9999 !important;
    background: rgba(0, 0, 0, 0.95);
    display: flex;
    justify-content: center;
    align-items: center;
    animation: fadeIn 0.5s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.fullscreen-surprise img {
    max-width: 95%;
    max-height: 95%;
    object-fit: contain;
    animation: pulse 2s infinite;
    border-radius: 10px;
    box-shadow: 
        0 0 50px rgba(255, 255, 255, 0.3),
        0 0 100px rgba(138, 43, 226, 0.4),
        0 0 150px rgba(75, 0, 130, 0.3);
}

@keyframes pulse {
    0% {
        transform: scale(1);
        box-shadow: 
            0 0 50px rgba(255, 255, 255, 0.3),
            0 0 100px rgba(138, 43, 226, 0.4),
            0 0 150px rgba(75, 0, 130, 0.3);
    }
    50% {
        transform: scale(1.02);
        box-shadow: 
            0 0 60px rgba(255, 255, 255, 0.4),
            0 0 120px rgba(138, 43, 226, 0.5),
            0 0 180px rgba(75, 0, 130, 0.4);
    }
    100% {
        transform: scale(1);
        box-shadow: 
            0 0 50px rgba(255, 255, 255, 0.3),
            0 0 100px rgba(138, 43, 226, 0.4),
            0 0 150px rgba(75, 0, 130, 0.3);
    }
}

/* زر إغلاق المفاجأة (اختياري) */
.close-surprise {
    position: absolute;
    top: 20px;
    right: 20px;
    background: rgba(255, 255, 255, 0.1);
    color: white;
    border: none;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    font-size: 24px;
    cursor: pointer;
    z-index: 10000;
    backdrop-filter: blur(5px);
    transition: all 0.3s ease;
}

.close-surprise:hover {
    background: rgba(255, 255, 255, 0.2);
    transform: rotate(90deg);
}

/* إخفاء كل المحتوى عند ظهور المفاجأة */
.hidden-content {
    display: none !important;
}

</style>

<div id="stars-container"></div>
""", unsafe_allow_html=True)

# ---------- JavaScript لإنشاء النجوم ----------
st.markdown("""
<script>
// إنشاء النجوم بشكل ديناميكي
function createStars() {
    const container = document.getElementById('stars-container');
    if (!container) return;
    
    // عدد النجوم
    const starCounts = {
        'star': 30,        // نجوم كبيرة
        'medium-star': 80, // نجوم متوسطة
        'small-star': 200, // نجوم صغيرة
        'distant-star': 300 // نجوم بعيدة
    };
    
    // إنشاء النجوم الثابتة
    Object.entries(starCounts).forEach(([className, count]) => {
        for (let i = 0; i < count; i++) {
            const star = document.createElement('div');
            star.className = className;
            
            // أحجام مختلفة حسب النوع
            let size;
            switch(className) {
                case 'star': size = Math.random() * 3 + 2; break;
                case 'medium-star': size = Math.random() * 2 + 1; break;
                case 'small-star': size = Math.random() * 1.5 + 0.5; break;
                case 'distant-star': size = Math.random() * 1 + 0.3; break;
            }
            
            // مواقع عشوائية
            const left = Math.random() * 100;
            const top = Math.random() * 100;
            
            // مدة التلألؤ عشوائية
            const twinkleDuration = Math.random() * 5 + 3;
            
            // تلوين النجوم الكبيرة بألوان مختلفة
            if (className === 'star') {
                const colors = ['#ffffff', '#e6f7ff', '#fff0f6', '#f6ffed'];
                const color = colors[Math.floor(Math.random() * colors.length)];
                star.style.backgroundColor = color;
            }
            
            star.style.width = `${size}px`;
            star.style.height = `${size}px`;
            star.style.left = `${left}vw`;
            star.style.top = `${top}vh`;
            star.style.setProperty('--twinkle-duration', `${twinkleDuration}s`);
            
            container.appendChild(star);
        }
    });
    
    // إنشاء النجوم المتساقطة (نيازك)
    function createShootingStar() {
        const shootingStar = document.createElement('div');
        shootingStar.className = 'shooting-star';
        
        // موقع البداية عشوائي
        const startLeft = Math.random() * 50;
        const startTop = Math.random() * 50;
        
        // مدة ومدة تأخير عشوائية
        const duration = Math.random() * 2 + 1;
        const delay = Math.random() * 15;
        
        shootingStar.style.left = `${startLeft}vw`;
        shootingStar.style.top = `${startTop}vh`;
        shootingStar.style.setProperty('--shooting-duration', `${duration}s`);
        shootingStar.style.animationDelay = `${delay}s`;
        
        container.appendChild(shootingStar);
        
        // إزالة النيزك بعد انتهاء الحركة
        setTimeout(() => {
            if (shootingStar.parentNode) {
                shootingStar.parentNode.removeChild(shootingStar);
            }
        }, (duration + delay) * 1000);
    }
    
    // إنشاء نيازك بشكل دوري
    setInterval(createShootingStar, 2000);
    
    // إنشاء بعض النجوم العملاقة (نجوم زائفة)
    for (let i = 0; i < 5; i++) {
        const giantStar = document.createElement('div');
        giantStar.style.position = 'absolute';
        giantStar.style.width = '100px';
        giantStar.style.height = '100px';
        giantStar.style.left = `${Math.random() * 100}vw`;
        giantStar.style.top = `${Math.random() * 100}vh`;
        giantStar.style.borderRadius = '50%';
        giantStar.style.background = 'radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%)';
        giantStar.style.filter = 'blur(10px)';
        container.appendChild(giantStar);
    }
}

// تشغيل إنشاء النجوم عند تحميل الصفحة
document.addEventListener('DOMContentLoaded', createStars);

// إعادة إنشاء النجوم عند تغيير حجم النافذة
window.addEventListener('resize', function() {
    const container = document.getElementById('stars-container');
    if (container) {
        container.innerHTML = '';
        createStars();
    }
});
</script>
""", unsafe_allow_html=True)

# ---------- SPLASH ----------
if st.session_state.page == "splash":
    st.markdown('<div class="title glow-text">كل عام وأنتِ بخير قمري 🤍</div>', unsafe_allow_html=True)

    if st.button("دوسي ✨"):
        st.session_state.page = "main"
        st.rerun()

# ---------- MAIN ----------
elif st.session_state.page == "main":
    
    # إذا كانت المفاجأة مفعلة، نعرضها فقط
    if st.session_state.surprise:
        # إضافة CSS لإخفاء كل المحتوى
        st.markdown("""
        <style>
        /* إخفاء كل المحتوى باستثناء المفاجأة */
        .main > div:not(:last-child) {
            display: none !important;
        }
        </style>
        """, unsafe_allow_html=True)
        
        # عرض المفاجأة بتغطية كاملة للشاشة
        st.markdown("""
        <div class="fullscreen-surprise">
            <img src="surprise.png" alt="شنو سر جمالج ؟">
            <button class="close-surprise" onclick="window.location.reload()">×</button>
        </div>
        """, unsafe_allow_html=True)
        
        # تشغيل الصوت تلقائياً
        st.audio("surprise.mp3", autoplay=True)
        
        # بعد 10 ثوانٍ، إلغاء المفاجأة
        time.sleep(10)
        st.session_state.surprise = False
        st.rerun()
    
    else:
        # المحتوى العادي عندما لا تكون هناك مفاجأة
        st.markdown('<div class="content-container">', unsafe_allow_html=True)
        
        st.markdown('<div class="center">', unsafe_allow_html=True)
        st.image("moon.png", width=220)
        st.markdown("<h3 class='glow-text'>for you 🤍</h3>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("### 🎧 سمعيهم ")
        st.audio("audio1.mp3")
        st.audio("audio2.mp3")

        if st.button("لا تدوسين هنا "):
            st.session_state.surprise = True
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)