import streamlit as st
import random
import time

# 1. 페이지 설정 및 디자인 (CSS 주입)
st.set_page_config(page_title="Modern OOTD", layout="centered")

st.markdown("""
    <style>
    /* 전체 배경 애니메이션 */
    .stApp {
        background: linear-gradient(-45deg, #0f2027, #203a43, #2b5876, #4e4376);
        background-size: 400% 400%;
        animation: gradient 15s ease infinite;
    }
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* 카드 스타일 (Glassmorphism) */
    .ootd-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        transition: transform 0.3s ease;
    }
    .ootd-card:hover {
        transform: translateY(-5px);
        border: 1px solid rgba(255, 255, 255, 0.3);
    }

    /* 텍스트 스타일 */
    .label { color: #888; font-size: 0.9rem; text-transform: uppercase; margin-top: 15px; }
    .value { color: #ffffff; font-size: 1.6rem; font-weight: 700; margin-bottom: 15px; }
    h1 { font-weight: 200 !important; letter-spacing: -1px; color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# 2. 로직 구현
tops = ["Black Minimal Blazer", "Oversized Cashmere Knit", "White Structure Shirt", "Charcoal Turtle Neck"]
bottoms = ["Wide Fit Wool Trousers", "Straight Raw Denim", "Clean Beige Chinos", "Black Semi-slacks"]
accs = ["Silver Square Watch", "Minimal Leather Belt", "Chain Necklace", "Bold Frame Glasses"]

st.title("Today's Vibe")
st.write("---")

# 버튼 클릭 시 세션 상태 업데이트
if st.button("Generate My Style"):
    with st.spinner('Curating your look...'):
        time.sleep(1) # 애니메이션 느낌을 위한 지연
        
        selected_top = random.choice(tops)
        selected_bottom = random.choice(bottoms)
        selected_acc = random.choice(accs)

        # 결과 카드 출력
        st.markdown(f"""
            <div class="ootd-card">
                <div class="label">Top</div>
                <div class="value">{selected_top}</div>
                <div class="label">Bottom</div>
                <div class="value">{selected_bottom}</div>
                <div class="label">Accessory</div>
                <div class="value">{selected_acc}</div>
            </div>
        """, unsafe_allow_html=True)
else:
    st.info("버튼을 눌러 오늘의 모던한 룩을 확인해보세요.")
