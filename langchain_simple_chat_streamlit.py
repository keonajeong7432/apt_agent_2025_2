import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# 1. .env 파일에서 GEMINI_API_KEY 불러오기
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.title("💬 제미나이 LangChain 챗봇")

if not api_key:
    st.error("GEMINI_API_KEY를 찾을 수 없습니다. .env 파일을 확인해 주세요.")
    st.stop()

# 2. LangChain LLM 객체 생성 (구글 제미나이 OpenAI 호환 엔드포인트 연결)
llm = ChatOpenAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7,
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# 3. 세션 상태(st.session_state)에 대화 기록 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        SystemMessage(content="너는 사용자를 친절하게 돕는 AI 어시스턴트야.")
    ]

# 4. 기존 대화 내용을 화면에 말풍선으로 출력
for msg in st.session_state["messages"]:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# 5. 사용자 입력창 및 실시간 스트리밍 응답 처리
if prompt := st.chat_input("메시지를 입력하세요..."):
    # 사용자 메시지 추가 및 화면 표시
    st.session_state["messages"].append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.write(prompt)

    # AI 응답 생성 및 화면 표시
    with st.chat_message("assistant"):
        response = st.write_stream(llm.stream(st.session_state["messages"]))
    
    # AI 응답을 대화 기록에 저장
    st.session_state["messages"].append(AIMessage(content=response))
#대화 방법 streamlit run langchain_simple_chat_streamlit.py
