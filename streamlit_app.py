import streamlit as st

# 웹 페이지 제목 및 안내 문구 설정
st.title("🌡️ 체온별 맞춤 대처 안내 시스템")
st.write("체온을 입력하시면 상태에 따른 행동 지침을 실시간으로 안내합니다.")
st.markdown("---")

# 1. 입력값 (Streamlit 위젯 사용)
# 기존 int(input())을 st.number_input으로 변환했습니다.
# 단계별로 숫자를 조절할 수 있도록 step=1(정수)을 설정했습니다.
tem = st.number_input(
    label='체온을 입력해주세요.', 
    min_value=30, 
    max_value=45, 
    value=36, 
    step=1
)

st.markdown("---")
st.subheader("📋 대처 방법 안내")

# 2. 핵심 로직: 체온에 따른 안내 목록 (기존 코드 그대로 유지)
tem_rules = [
    (40, '당장 병원에 가세요!'),
    (38, '약을 먹고 쉬세요.'),
    (36, '정상입니다.')
]

# 3. 출력값: 체온에 따른 대처방법 안내 및 시각화 (print 대신 st 위젯 사용)
for threshold, message in tem_rules:
    if tem >= threshold:
        # 체온의 심각도에 따라 알맞은 색상 상자로 출력
        if threshold == 40:
            st.error(f"🚨 {message}")  # 빨간색 경고창
        elif threshold == 38:
            st.warning(f"💊 {message}")  # 노란색 주의창
        elif threshold == 36:
            st.success(f"✅ {message}")  # 초록색 성공창
        break
else:
    # 36도 미만일 때 (기존 else 구조 유지)
    st.info('🥶 체온이 낮아요. 몸을 따뜻하게 해주세요.')  # 파란색 정보창