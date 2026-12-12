import visualizer as vs
import streamlit as st
import pandas as pd
from config import AppConfig
from google import genai
import time

#dialog functions
@st.dialog("Settings", width="medium")
def open_setting():
    #settings form
    with st.form("Settings"):
        #change speed
        new_speed = st.slider("Step Delays(ms)", min_value=100, max_value=2000, value=ac.play_speed)
        ac.set_speed(new_speed)
        #change array length
        new_arr_len = st.number_input(
            "Array Length",
            min_value=5,
            max_value=30,
            value=int(ac.arr_len),
            step=1
        )
        ac.set_arr_len(new_arr_len)
        ac.set_random_arr()

        #buttons
        col_1, col_2 = st.columns(2)
        with col_1:
            if st.form_submit_button("Save",width="stretch"):
                st.toast("Changes Saved!")
                st.rerun()
        with col_2:
            if st.form_submit_button("Default", width="stretch"):
                ac.set_speed(600)
                ac.set_arr_len(15)
                st.toast("Set to Default!")
                st.rerun()

@st.dialog("Customize Array", width="medium")
def customize_array():
    with st.form("Customize Array"):
        #Test Feature - Customize array
        df = pd.DataFrame([ac.get_arr()], columns=[i for i in range(len(ac.get_arr()))])
        edited_df = st.data_editor(df, hide_index=True, column_config=
                                   {col: st.column_config.NumberColumn(min_value=1, max_value=100, required=True)
                                    for col in df.columns})
        new_arr = edited_df.iloc[0].tolist()
        if st.form_submit_button("Save"):
            ac.set_costom_arr(new_arr)
            st.rerun()

#Initialise
if "main_option" not in st.session_state:
    st.session_state.main_option = "Sorting"

if "sorting_option" not in st.session_state:
    st.session_state.sorting_option = "Bubble Sort"

if "app_config" not in st.session_state:
    st.session_state.app_config = AppConfig()
    ac = st.session_state.app_config
    ac.set_random_arr()
else:
    ac = st.session_state.app_config


#State choices
main_option_list = ["Sorting", "Searching", "Routing", "Test Features"]
sorting_option_list = ["Bubble Sort",
                        "Selection Sort",
                        "Insertion Sort",
                        "Merge Sort",
                        "Quick Sort"]
#Sidebar
with st.sidebar:
    st.markdown('''
        # **Algorithm Visualizer**
        ###### Author: Liu Yihe ([@OliverLiu0406](https://github.com/OliverLiu0406))
    ''')
    st.divider()
    for opt in main_option_list:
        is_active = st.session_state.main_option == opt
        if st.button(opt, type="primary" if is_active else "secondary", width="stretch"):
            st.session_state.main_option = opt
            st.rerun()
    st.divider()
    if st.button("Settings", icon=":material/settings:", help="Settings"):
        open_setting()

#Main Page
if st.session_state.main_option == "Sorting":
    sorting_opt = st.selectbox(label="Select an algorithm", options=sorting_option_list, filter_mode=None)

    if sorting_opt == "Bubble Sort":
        vs.print_bubble(ac.arr.copy(), ac.play_speed)
    elif sorting_opt == "Selection Sort":
        vs.print_selection(ac.arr.copy(), ac.play_speed)
    elif sorting_opt == "Insertion Sort":
        vs.print_insertion(ac.arr.copy(), ac.play_speed)
    elif sorting_opt == "Merge Sort":
        vs.print_merge(ac.arr.copy(), ac.play_speed)
    elif sorting_opt == "Quick Sort":
        vs.print_quick(ac.arr.copy(), ac.play_speed)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Random", icon=":material/refresh:"):
            ac.set_random_arr()
            st.rerun()
    with col2:
        if st.button("Customize Array", icon=":material/edit_square:"):
            customize_array()
elif st.session_state.main_option == "Searching":
    st.info("This page is under development. Please vist another time:>")
            
elif st.session_state.main_option == "Routing":
    st.info("This page is under development. Please vist another time:>")

elif st.session_state.main_option == "Test Features":
    def stream_reply(prompt):
        start = time.perf_counter()
        stream = client.interactions.create(
            model="gemini-3.5-flash-lite",
            input=prompt,
            generation_config={"thinking_level": "low"},
            stream=True,
        )
        st.write(f"First word: {(time.perf_counter() - start):.2f}s")
        for event in stream:
            if event.event_type == "step.delta" and event.delta.type == "text":
                yield event.delta.text

    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    prompt = st.chat_input("Reply")
    if prompt:
        start = time.perf_counter()
        with st.chat_message("user"):
            st.write(prompt)
        with st.chat_message("assistant"):
            with st.spinner("thinking..."):
                try:
                    st.write_stream(stream_reply(prompt))
                except Exception as e:
                    st.error(f"Failed{e}")
                    st.stop
        total = time.perf_counter() - start
        st.write(f"Time used: {total:.2f}s")