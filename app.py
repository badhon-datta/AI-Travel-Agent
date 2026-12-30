# pylint: disable = invalid-name
import os
import uuid

import streamlit as st
from langchain_core.messages import HumanMessage

from agents.agent import Agent

# Page configuration (must be the first Streamlit command)
st.set_page_config(
    page_title='AI Travel Agent',
    page_icon='✈️',
    layout='wide',
    initial_sidebar_state='expanded',
)


def populate_envs(sender_email, receiver_email, subject):
    os.environ['FROM_EMAIL'] = sender_email
    os.environ['TO_EMAIL'] = receiver_email
    os.environ['EMAIL_SUBJECT'] = subject


def send_email(sender_email, receiver_email, subject, thread_id):
    try:
        populate_envs(sender_email, receiver_email, subject)
        config = {'configurable': {'thread_id': thread_id}}
        with st.spinner('Sending your itinerary...'):
            st.session_state.agent.graph.invoke(None, config=config)
        st.success('Email sent successfully!')
        for key in ['travel_info', 'thread_id']:
            st.session_state.pop(key, None)
    except Exception as e:
        st.error(f'Error sending email: {e}')


def initialize_agent():
    if 'agent' not in st.session_state:
        st.session_state.agent = Agent()


def render_custom_css():
    st.markdown(
        '''
        <style>
        /* Soft gradient background for the main app */
        .stApp {
            background: linear-gradient(135deg, #f4f7fb 0%, #e9f0f7 100%);
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }

        /* Hide default Streamlit footer and top header decoration */
        footer {visibility: hidden;}
        header {background: transparent !important;}

        /* Centered hero header */
        .hero-box {
            text-align: center;
            padding: 1.5rem 1rem 1rem 1rem;
            margin-bottom: 1.2rem;
        }
        .main-title {
            font-size: 2.8rem;
            font-weight: 800;
            background: linear-gradient(90deg, #0f4c81 0%, #00a8a8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.3rem;
            letter-spacing: -0.02em;
        }
        .sub-title {
            font-size: 1.05rem;
            color: #4a5568;
            font-weight: 400;
        }

        /* Card styling for input and output sections */
        .card {
            background: #ffffff;
            padding: 1.8rem 2rem;
            border-radius: 16px;
            box-shadow: 0 10px 30px rgba(15, 76, 129, 0.08);
            border: 1px solid rgba(15, 76, 129, 0.06);
            margin-bottom: 1.5rem;
        }

        /* Text area styling */
        .stTextArea textarea {
            border-radius: 12px !important;
            border: 1.5px solid #cbd5e1 !important;
            padding: 1rem !important;
            font-size: 0.98rem !important;
            background-color: #f8fafc !important;
            color: #1e293b !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }
        .stTextArea textarea:focus {
            border-color: #00a8a8 !important;
            box-shadow: 0 0 0 3px rgba(0, 168, 168, 0.15) !important;
            background-color: #ffffff !important;
        }

        /* Primary button styling */
        .stButton > button {
            background: linear-gradient(90deg, #0f4c81 0%, #00a8a8 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.65rem 1.8rem !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            letter-spacing: 0.01em;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
            box-shadow: 0 4px 14px rgba(15, 76, 129, 0.25);
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(15, 76, 129, 0.35);
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background: #ffffff;
            border-right: 1px solid #e2e8f0;
        }
        .sidebar-tip {
            background: #f0f9ff;
            border-left: 4px solid #0f4c81;
            padding: 0.8rem 1rem;
            border-radius: 8px;
            font-size: 0.88rem;
            color: #1e3a5f;
            margin-top: 1rem;
        }

        /* Output markdown card */
        .result-header {
            font-size: 1.5rem;
            font-weight: 700;
            color: #0f4c81;
            margin-bottom: 1rem;
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 0.5rem;
        }
        </style>
        ''',
        unsafe_allow_html=True,
    )


def render_sidebar():
    with st.sidebar:
        st.image('images/ai-travel.png', use_container_width=True)
        st.markdown('### AI Travel Assistant')
        st.caption('Powered by LangGraph, SerpApi & Gemini')
        st.markdown(
            '''
            <div class="sidebar-tip">
                <strong>Pro tip for best results:</strong><br/>
                Include your <b>origin</b>, <b>destination</b>, <b>exact future dates</b> (YYYY-MM-DD), and <b>number of travelers</b>.
            </div>
            ''',
            unsafe_allow_html=True,
        )
        st.divider()
        st.markdown('**Quick Sample Prompts**')
        if st.button('🏰 Udaipur (4 Days)', use_container_width=True):
            st.session_state['query'] = (
                'Plan a 4-day, 3-night trip to Udaipur, Rajasthan for 2 adults and 0 children, '
                'departing from New Delhi (DEL) to Udaipur (UDR).\n\n'
                'Check-in date / Departure date: 2027-01-15\n'
                'Check-out date / Return date: 2027-01-18'
            )
        if st.button('🏖️ Goa Beach Weekend', use_container_width=True):
            st.session_state['query'] = (
                'Plan a 3-day, 2-night trip to Goa for 2 adults, '
                'departing from Bengaluru (BLR) to Goa (GOI).\n\n'
                'Check-in date / Departure date: 2027-02-12\n'
                'Check-out date / Return date: 2027-02-14'
            )


def render_ui():
    st.markdown(
        '''
        <div class="hero-box">
            <div class="main-title">✈️ AI Travel Agent</div>
            <div class="sub-title">Your personal trip planner for live flights, curated hotels, and day-by-day itineraries.</div>
        </div>
        ''',
        unsafe_allow_html=True,
    )

    # Center column for a clean, focused layout
    _, center_col, _ = st.columns([0.1, 0.8, 0.1])
    with center_col:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        user_input = st.text_area(
            'Where would you like to go?',
            height=150,
            key='query',
            placeholder='Example: Plan a 4-day trip to Udaipur from Delhi (DEL to UDR) for 2 adults, 2027-01-15 to 2027-01-18...',
        )
        col_btn, _ = st.columns([1, 2])
        with col_btn:
            submit_clicked = st.button('✨ Plan My Trip', use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    return user_input, submit_clicked, center_col


def process_query(user_input, container):
    with container:
        if not user_input:
            st.warning('Please enter a travel query first.')
            return

        try:
            thread_id = str(uuid.uuid4())
            st.session_state.thread_id = thread_id

            messages = [HumanMessage(content=user_input)]
            config = {'configurable': {'thread_id': thread_id}}

            with st.spinner('Searching live flights, hotels, and crafting your itinerary...'):
                result = st.session_state.agent.graph.invoke({'messages': messages}, config=config)

            raw_content = result['messages'][-1].content
            if isinstance(raw_content, list):
                formatted_text = ''.join(
                    block.get('text', '') if isinstance(block, dict) else str(block)
                    for block in raw_content
                )
            else:
                formatted_text = str(raw_content)

            st.session_state.travel_info = formatted_text

        except Exception as e:
            st.error(f'Error: {e}')


def render_results(container):
    if 'travel_info' in st.session_state:
        with container:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown('<div class="result-header">🗺️ Your Curated Travel Plan</div>', unsafe_allow_html=True)
            st.markdown(st.session_state.travel_info)
            st.markdown('</div>', unsafe_allow_html=True)


def render_email_form(container):
    with container:
        with st.expander('📧 Send this itinerary via email'):
            with st.form(key='email_form'):
                col1, col2 = st.columns(2)
                with col1:
                    sender_email = st.text_input('Sender Email')
                with col2:
                    receiver_email = st.text_input('Receiver Email')
                subject = st.text_input('Email Subject', 'Your AI Travel Itinerary')
                submit_button = st.form_submit_button(label='Send Email')

            if submit_button:
                if sender_email and receiver_email and subject:
                    send_email(sender_email, receiver_email, subject, st.session_state.thread_id)
                else:
                    st.error('Please fill out all email fields.')


def main():
    initialize_agent()
    render_custom_css()
    render_sidebar()
    user_input, submit_clicked, center_col = render_ui()

    if submit_clicked:
        process_query(user_input, center_col)

    render_results(center_col)
    if 'travel_info' in st.session_state:
        render_email_form(center_col)


if __name__ == '__main__':
    main()