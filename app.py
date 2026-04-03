import streamlit as st

st.title("🧹 청소 견적 매니저")

# 1. 입력 섹션
py = st.number_input("평수 입력", min_value=1, value=20)
type = st.radio("청소 유형", ["입주(짐 없음) - 1.5만", "거주(짐 있음) - 2.0만", "분진 많음 - 2.0만"])
workers = st.slider("투입 인원(명)", 1, 5, 2)

# 2. 가격 계산 로직
price = 15000 if "1.5만" in type else 20000
total_price = py * price

# 3. 시간 계산 로직
effort = 12 if py < 30 else 18
est_hours = effort / workers

# 4. 결과 출력
st.write("---")
st.subheader(f"💰 예상 견적: {total_price:,} 원")
st.write(f"⏳ 예상 소요 시간: 약 {est_hours:.1f}시간 ({workers}명 기준)")
