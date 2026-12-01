import streamlit as st
from google import genai

st.set_page_config(page_title="مساعد الصفحة الذكي", page_icon="💬")
st.title("💬 مرحباً بك! كيف أساعدك اليوم؟")

with open("data.txt", "r", encoding="utf-8") as f:
    page_info = f.read()

client = genai.Client(vertexai=True, api_key=st.secrets["GEMINI_API_KEY"])


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("اكتب سؤالك هنا..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    instructions = f"""
    أنت أدمن ومساعد خدمة عملاء محترف. أجب عن سؤال العميل بلباقة واختصار بالاعتماد فقط على المعلومات التالية:
    {page_info}
    إذا كان السؤال خارج هذه المعلومات، اعتذر بلطف وأخبره أن فريق الإدارة سيتواصل معه قريباً.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{instructions}\n\nسؤال العميل: {prompt}"
    )

    with st.chat_message("assistant"):
        st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
