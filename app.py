import streamlit as st

st.title("🧹 청소 견적 매니저")

# 1. 입력 섹션
py = st.number_input("평수를 입력하세요", min_value=1, value=20)
type = st.radio("청소 유형", ["입주(짐 없음)", "거주(짐 있음)", "입주(분진 많음)"])
workers = st.slider("투입 인원(명)", 1, 5, 3)

# 2. 가격 로직
base_price = 15000
if type == "거주(짐 있음)" or type == "입주(분진 많음)":
    base_price = 20000

total_price = py * base_price

# 3. 시간 로직 (친구 데이터 기반 근사치)
if py < 30:
    total_hours = 12 / workers
else:
    total_hours = 18 / workers

# 4. 결과 출력
st.subheader(f"💰 예상 견적: {total_price:,} 원")
st.info(f"⏳ 예상 소요 시간: 약 {total_hours:.1f}시간 (인원 {workers}명 기준)")
