import os
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# 1. 환경 변수(.env) 로드
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

st.title("🏫 한라대학교 캠퍼스 · 교수님 연구실 안내 챗봇")
st.caption("강의실 위치나 교수님 연구실 호실을 물어보세요!")

if not api_key:
    st.error("GEMINI_API_KEY를 찾을 수 없습니다. .env 파일을 확인해 주세요.")
    st.stop()

# 2. 한라대 위치 데이터 파일 읽어오기
try:
    with open("halla_info.txt", "r", encoding="utf-8") as f:
        campus_data = f.read()
except FileNotFoundError:
    st.error("halla_info.txt 파일이 없습니다. 같은 폴더에 위치 정보 파일을 먼저 만들어 주세요.")
    st.stop()

# 3. 제미나이 모델 연결
# URL 복사 시 잘림 방지용 조립
gemini_url = "https://" + "generativelanguage.googleapis.com" + "/v1beta/openai/"

llm = ChatOpenAI(
    model="gemini-3.5-flash-lite",
    temperature=0.2,
    api_key=api_key,
    base_url=gemini_url
)


# 4. 시스템 프롬프트 설정 (제공된 데이터만 기반으로 답변하도록 규칙 지정)
system_prompt = f"""
너는 한라대학교 학생들에게 강의실과 교수님 연구실 위치를 정확하게 안내하는 캠퍼스 도우미야.
반드시 아래 [한라대학교 안내 데이터]에 있는 내용만 바탕으로 친절하게 답변해.

[규칙]
1. 데이터에 없는 교수님이나 강의실을 물어보면 절대 추측해서 지어내지 말고, "현재 등록된 정보에는 해당 교수님(또는 강의실)의 위치가 없습니다. 학과 사무실이나 학교 홈페이지를 확인해 주세요."라고 답변할 것.
2. 건물명과 호실 번호는 **굵은 글씨**로 강조해서 한눈에 보기 쉽게 알려줄 것.

[한라대학교 안내 데이터]
{campus_data}
"""

# 5. 대화 기록 초기화
if "messages" not in st.session_state:
    st.session_state["messages"] = [SystemMessage(content=system_prompt)]

# 6. 이전 대화 화면 출력
for msg in st.session_state["messages"]:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# 7. 질문 입력 및 답변 생성
if prompt := st.chat_input("예: AI정보보안학과 교수님 연구실이 어디야? / 이지연 교수님 연구실이 어디야?"):
    st.session_state["messages"].append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = st.write_stream(llm.stream(st.session_state["messages"]))
    
    st.session_state["messages"].append(AIMessage(content=response))
