import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="gemini-3.5-flash-lite",
    temperature=0.7,
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

# 1. 프롬프트 템플릿 (과거 대화 기록이 들어갈 자리 포함)
prompt = ChatPromptTemplate.from_messages([
    ("system", "너는 사용자를 친절하게 돕는 AI 상담사야."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{input}")
])

chain = prompt | llm

# 2. 세션별 대화 기록 저장 함수
store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

# 3. 메모리가 결합된 챗봇 실행 객체 생성
chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)
config = {"configurable": {"session_id": "user_1"}}

# 첫 번째 질문 (이름 알려주기)
res1 = chatbot.invoke({"input": "안녕! 내 이름은 철수야."}, config=config)
print("AI:", res1.content)

# 두 번째 질문 (이전 대화를 기억하는지 확인)
res2 = chatbot.invoke({"input": "내 이름이 뭐라고 했지?"}, config=config)
print("AI:", res2.content)
