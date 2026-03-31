import streamlit as st

# 페이지 설정: 중앙 집중형 레이아웃
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# CSS: 주황색 디자인 및 레이아웃 디테일 수정
st.markdown("""
    <style>
    /* 전체 배경 흰색 */
    .stApp { background-color: #ffffff; }

    /* 박스 테두리 및 여백 (첫 번째 사진 스타일) */
    [data-testid="column"] {
        border: 1px solid #f0f0f0;
        border-radius: 12px;
        padding: 25px;
        background-color: #ffffff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.03);
    }

    /* Submit 버튼: 쨍한 주황색 (#FF7F27) */
    div.stButton > button:first-child {
        background-color: #FF7F27 !important;
        color: white !important;
        border: none !important;
        font-weight: bold !important;
        height: 50px;
        font-size: 1.1rem;
    }

    /* Clear 버튼: 회색 */
    div.stButton > button[key="clear_btn"] {
        background-color: #E9ECEF !important;
        color: #495057 !important;
        border: none !important;
        height: 50px;
    }

    /* 슬라이더 주황색 포인트 */
    .stSlider > div > div > div > div {
        background-color: #FF7F27 !important;
    }

    /* 입력 필드 라벨 굵게 */
    label { font-weight: bold !important; color: #333 !important; }
    </style>
    """, unsafe_allow_html=True)

# 제목 영역
st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# --- 상태 관리 ---
if 'total_val' not in st.session_state:
    st.session_state.total_val = 100000.0
if 'tip_val' not in st.session_state:
    st.session_state.tip_val = 10

# 레이아웃 구성
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력창")
    # 1. 총 금액
    total_in = st.number_input("총 금액 (원)", value=float(st.session_state.total_val), step=1000.0)
    
    # 2. 인원 수
    num_people = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)
    
    # 3. 팁/서비스 비율 (%) - 사진처럼 슬라이더 + 숫자창 + 리셋 버튼 구성
    st.write("**팁/서비스 비율 (%)**")
    t_col1, t_col2, t_col3 = st.columns([5, 2, 1])
    with t_col1:
        # 슬라이더
        tip_slider = st.slider("팁 슬라이더", 0, 20, st.session_state.tip_val, label_visibility="collapsed")
    with t_col2:
        # 숫자 입력창
        tip_num = st.number_input("팁 숫자", 0, 20, tip_slider, label_visibility="collapsed")
    with t_col3:
        # 새로고침 버튼 (10%로 리셋)
        if st.button("↺"):
            st.session_state.tip_val = 10
            st.rerun()
    
    # 최종 선택된 팁 비율 업데이트
    st.session_state.tip_val = tip_num

    # 버튼 배치
    b_col1, b_col2 = st.columns(2)
    with b_col1:
        if st.button("Clear", key="clear_btn"):
            st.session_state.total_val = 100000.0
            st.session_state.tip_val = 10
            st.rerun()
    with b_col2:
        submit_btn = st.button("Submit")

# 계산 로직
total_with_tip = total_in * (1 + st.session_state.tip_val / 100)
per_person = total_with_tip / num_people

with col2:
    st.subheader("결과창")
    # 4. 1인당 금액 (수정 시 왼쪽 총 금액 역계산)
    per_person_in = st.number_input("1인당 금액 (원)", value=float(int(per_person)), step=100.0)
    
    if per_person_in != float(int(per_person)):
        new_total = (per_person_in * num_people) / (1 + st.session_state.tip_val / 100)
        st.session_state.total_val = new_total
        st.rerun()

    # 5. 팁 포함 총 금액
    st.text_input("팁 포함 총 금액 (원)", value=f"{int(total_with_tip)}", disabled=True)

if submit_btn:
    st.success(f"계산 완료! 1인당 {int(per_person)}원입니다.")