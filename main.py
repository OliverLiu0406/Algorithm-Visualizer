import numpy as np
import sort_algo as sa
import visualizer as vs
import streamlit as st
from config import config

#Help functions
@st.dialog("Settings", icon=":material/settings:", width="medium")
def open_setting():
    #settings form
    with st.form("Settings"):
        #change speed
        new_speed = st.slider("Set play speed(ms)", min_value=100, max_value=2000, value=config.play_speed)
        ac.set_speed(new_speed)
        #change array length
        new_arr_len = st.number_input(
            "Set array length",
            min_value=5,
            max_value=30,
            value=int(ac.arr_len),
            step=1
        )
        ac.set_arr_len(new_arr_len)
        #custom array
        st.number_input("Insert a number")

        #buttons
        col_1, col_2 = st.columns(2)
        with col_1:
            if st.form_submit_button("Save & Refresh"):
                st.toast("Changes Saved!")
                st.rerun()
        with col_2:
            if st.form_submit_button("Back to Default"):
                ac.set_speed(600)
                ac.set_arr_len(15)
                st.toast("Back to Default!")
                st.rerun()

#Initialise
if "main_option" not in st.session_state:
    st.session_state.main_option = "Sorting"

if "sorting_option" not in st.session_state:
    st.session_state.sorting_option = "Bubble Sort"

if "app_config" not in st.session_state:
    st.session_state.app_config = config
    ac = st.session_state.app_config
    ac.set_random_arr()
else:
    ac = st.session_state.app_config


#State choices
main_option_list = ["Sorting", "Searching", "Graph"]
sorting_option_list = ["Bubble Sort",
                        "Selection Sort",
                        "Insertion Sort",
                        "Merge Sort",
                        "Quick Sort"]

#Sidebar
with st.sidebar:
    st.header("Menu")
    for opt in main_option_list:
        is_active = st.session_state.main_option == opt
        if st.button(opt, type="primary" if is_active else "secondary", width="stretch"):
            st.session_state.main_option = opt
            st.rerun()
    if st.button("Settings"):
        open_setting()

#Main Page
if st.session_state.main_option == "Sorting":
    sorting_opt = st.selectbox(label="Select an algorithm", options=sorting_option_list)

if sorting_opt == "Bubble Sort":
    vs.print_bubble(ac.arr, ac.play_speed)
elif sorting_opt == "Selection Sort":
    vs.print_selection(ac.arr, ac.play_speed)
elif sorting_opt == "Insertion Sort":
    vs.print_insertion(ac.arr, ac.play_speed)

if st.button("Random / Refresh", icon=":material/refresh:"):
    ac.set_random_arr()
    st.rerun()
            