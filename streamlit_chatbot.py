# import uuid
# import streamlit as st
# from langgraph_chatbot_backend import chatbot
# from langchain_core.messages import HumanMessage




# def generate_session_id():
#     thread_id = uuid.uuid4()
#     return thread_id


# def reset_chat():
#     thread_id = generate_session_id()
#     st.session_state['thread_id'] = thread_id
#     st.session_state['message_history'] = []
#     add_thread(st.session_state['thread_id'])


# def add_thread(thread_id):
#     if thread_id not in st.session_state['chat_threads']:
#         st.session_state['chat_threads'].append(thread_id)


# def load_conversation(thread_id):
#     return chatbot.get_state(config={'configurable': {'thread_id': thread_id}}).values['messages']




# if 'message_history' not in st.session_state:
#     st.session_state['message_history'] = []

# if "thread_id" not in st.session_state:
#     st.session_state['thread_id'] = generate_session_id()

# if 'chat_threads' not in st.session_state:
#      st.session_state['chat_threads'] = []

# add_thread(st.session_state['thread_id'])


# ##### UI SideBar ####
# st.sidebar.title('LangGraph Chatbot')


# if st.sidebar.button('New Chat'):
#     reset_chat()

# st.sidebar.header('🕐 My Conversations')


# for thread_id in st.session_state['chat_threads']:
#     if st.sidebar.button(str(thread_id)):
#         st.session_state['thread_id'] = thread_id
#         messages = load_conversation(thread_id)

#         temp_messages = []

#         for message in messages:
#             if isinstance(messages, HumanMessage):
#                 role = 'user'
#             else:
#                 role='assistance'
#             temp_messages.append({
#                 'role':role,
#                 'content':messages.content
#             })
#         st.session_state['message_history'] = temp_messages





# CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}

# # loading the conversation history
# for message in st.session_state['message_history']:
#     with st.chat_message(message['role']):
#         st.text(message['content'])



# user_input = st.chat_input('Type here',
#                )

# if user_input:

#     # first add the message to message_history
#     st.session_state['message_history'].append({'role': 'user', 'content': user_input})
#     with st.chat_message('user'):
#         st.text(user_input)

#     # first add the message to message_history
#     with st.chat_message('assistant'):

#         ai_message = st.write_stream(
#             message_chunk.content for message_chunk, metadata in chatbot.stream(
#                 {'messages': [HumanMessage(content=user_input)]},
#                 config= CONFIG,
#                 stream_mode= 'messages'
#             )
#         )

#     st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})










# # Response at one go
#     # response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)
#     # ai_message = response['messages'][-1].content
    
#     # st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
#     # with st.chat_message('assistant'):
#     #     st.text(ai_message)

   
   
import uuid
import streamlit as st
from langgraph_chatbot_backend import chatbot
from langchain_core.messages import HumanMessage

# Constants
NEW_CHAT_BUTTON_TEXT = '🆕 New Chat'
CHAT_TITLE = '🤖 LangGraph Chatbot'

# Custom CSS
st.markdown(
    """
    <style>
    .stChatMessage {
        border-radius: 10px;
        padding: 10px;
        margin: 5px 0;
    }
    .user {
        background-color: #e1f5fe;  /* Light blue */
        color: #0d47a1;  /* Dark blue */
    }
    .assistant {
        background-color: #ffe0b2;  /* Light orange */
        color: #e65100;  /* Dark orange */
    }
    .stSidebar {
        background-color: #fafafa;  /* Light grey */
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Utility functions
def generate_thread_id():
    return uuid.uuid4()

def reset_chat():
    thread_id = generate_thread_id()
    st.session_state['thread_id'] = thread_id
    add_thread(thread_id)
    st.session_state['message_history'] = []

def add_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)

def load_conversation(thread_id):
    return chatbot.get_state(config={'configurable': {'thread_id': thread_id}}).values['messages']

# Session Setup
if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []
if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()
if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = []

add_thread(st.session_state['thread_id'])

# Sidebar UI
st.sidebar.title(CHAT_TITLE)
st.sidebar.markdown("Ask anything and the chatbot will respond!")

if st.sidebar.button(NEW_CHAT_BUTTON_TEXT):
    reset_chat()

st.sidebar.header('My Conversations')
for thread_id in st.session_state['chat_threads'][::-1]:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)
        st.session_state['message_history'] = [{'role': 'user' if isinstance(msg, HumanMessage) else 'assistant', 'content': msg.content} for msg in messages]




# Main UI


for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        message_content = message['content']
        st.markdown(f"<div class='{message['role']}'>{message_content}</div>", unsafe_allow_html=True)

user_input = st.chat_input('🤖 Ask me anything!')
if user_input:
    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.markdown(f"<div class='user'>{user_input}</div>", unsafe_allow_html=True)

    #  AI response
    CONFIG = {'configurable': {'thread_id': st.session_state['thread_id']}}
    with st.chat_message('assistant'):
        ai_message = st.write_stream(
            message_chunk.content for message_chunk, metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode='messages'
            )
        )
    st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})

