import streamlit as st
import random

st.title("🎮 재미있는 학습 놀이터")

game = st.radio("어떤 놀이를 할까요?", ["구구단 게임", "더하기 게임", "한글 타자", "영어 단어"], horizontal=True)

if game == "구구단 게임":
    st.subheader("🔢 도전! 구구단")
    if 'num1' not in st.session_state:
        st.session_state.num1 = random.randint(2, 9)
        st.session_state.num2 = random.randint(1, 9)
    
    st.write(f"문제: {st.session_state.num1} x {st.session_state.num2} = ?")
    ans = st.number_input("정답은?", step=1)
    
    if st.button("정답 확인"):
        if ans == st.session_state.num1 * st.session_state.num2:
            st.success("정답입니다! 🎉")
            del st.session_state.num1 # 다음 문제를 위해 초기화
        else:
            st.error("다시 한번 생각해봐요! 💪")