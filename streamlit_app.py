import streamlit as st

# 페이지 제목 설정
st.title("📦 배송비 계산 프로그램")
st.write("회원 상태와 주문 금액을 입력하시면 총 결제 금액을 알려드립니다.")

st.divider()  # 선 긋기

# 1. 사용자 입력 받기
# 라디오 버튼을 이용해 'y' 또는 'n'을 직관적으로 선택하게 합니다.
member = st.radio(
    "정기 회원입니까?",
    options=["예 (y)", "아니오 (n)"],
    index=1  # 기본값을 '아니오'로 설정
)

# 숫자 입력창을 이용해 주문 금액을 받습니다. (기본값 0, 1000원 단위로 조절 가능)
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, step=1000, value=0)

st.divider()

# 2. 배송비 계산 및 결과 출력
if total >= 0:
    if member == "예 (y)":
        st.success("🎉 정기 회원으로 배송비가 면제됩니다.")
        # total 값 변동 없음
    else:
        st.info("🚚 배송비 3,000원이 부과됩니다.")
        total += 3000

    # 최종 금액 강조 출력
    st.metric(label="총 결제 금액", value=f"{total:,} 원")