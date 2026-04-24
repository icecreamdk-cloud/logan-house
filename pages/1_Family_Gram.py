import streamlit as st
import datetime

st.title("📸 가족 인별그램")

# 글쓰기 영역
with st.expander("📝 오늘의 소식 올리기"):
    user = st.selectbox("누가 올리나요?", ["아빠", "지한이", "차대리님"])
    content = st.text_area("오늘 어떤 일이 있었나요?")
    uploaded_file = st.file_uploader("사진을 올려주세요", type=['png', 'jpg', 'jpeg'])
    if st.button("게시하기"):
        st.success("게시글이 저장되었습니다! (현재는 화면에만 표시됩니다)")

st.divider()

# 임시 게시글 데이터 (나중에 DB나 파일로 연결할 예정)
st.subheader("👨‍👩‍👦 가족 타임라인")
col1, col2 = st.columns([1, 4])
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=50) # 아바타 예시
with col2:
    st.markdown("**아빠** (2026-04-24)")
    st.write("오늘 드디어 리눅스 서버 홈페이지 배포 성공! 지한아 같이 놀자!")
    if st.button("❤️ 좋아요 5개"):
        st.balloons()