import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Page config
st.set_page_config(page_title="LangChain Chatbot", page_icon="🤖")
st.title("Chatbot with Runtime API Key (LangChain)")

# Step 1: Take API key at runtime
openai_api_key = st.text_input("Enter your OpenAI API Key", type="password")

# Step 2: Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 3: Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Step 4: Take user input
if prompt := st.chat_input("Type your message..."):
    if not openai_api_key:
        st.error("Please enter your OpenAI API key above.")
    else:
        # Save user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # LangChain setup
        llm = ChatOpenAI(
            model="gpt-4o-mini",   # or "gpt-4o", "gpt-3.5-turbo", etc.
            api_key=openai_api_key,
        )

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful assistant."),
            ("user", "{question}")
        ])

        chain = prompt_template | llm | StrOutputParser()

        # Run chain
        bot_reply = chain.invoke({"question": prompt})

        # Save and display assistant message
        st.session_state.messages.append(
            {"role": "assistant", "content": bot_reply}
        )
        with st.chat_message("assistant"):
            st.markdown(bot_reply)
