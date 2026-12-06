import numpy as np
import sort_algo as sa
import plotly.graph_objects as go
import streamlit as st

def fig_dict_generator(initial_arr, frame_data, playspeed, tittle="tittle"):
    fig_dict = {
        "data": [{"y":initial_arr, "marker": {"color":"royalblue"}, "type": "bar"}],
        "layout": {
            "title": tittle,
            "yaxis": {"range": [0, 110]},
            "xaxis": {"showticklabels": False},
            "dragmode": False,
            "updatemenus": [{
                "type": "buttons",
                "showactive": False,
                "y": -0.05,
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [None, {"frame": {"duration": playspeed, "redraw": True}, "fromcurrent": True}]
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [[None], {"frame": {"duration": 0, "redraw": False}, "mode": "immediate"}]
                    }
                ]

            }],
            "sliders": [{
                "active": 0,
                "currentvalue": {"prefix": "Step: "},
                "steps": [{
                    "label": str(i),
                    "method": "animate",
                    "args": [[f"step_{i}"], {"frame": {"duration": 0, "redraw": True}, "mode": "immediate"}]
                } for i in range(len(frame_data))]
            }]
        },
        "frames": frame_data
    }
    return fig_dict

def print_bubble(arr, playspeed=600):
    final_arr, frame_data, step_count = sa.bubble_sort(arr.copy())
    fig_dict = fig_dict_generator(arr, frame_data, playspeed, "Bubble Sort")
    st.plotly_chart(fig_dict, width="stretch", config={"displayModeBar": False})

def print_selection(arr, playspeed=600):
    final_arr, frame_data, step_count = sa.selection_sort(arr.copy())
    fig_dict = fig_dict_generator(arr, frame_data, playspeed, "Selection Sort")
    st.plotly_chart(fig_dict, width="stretch", config={"displayModeBar": False})

def print_insertion(arr, playspeed=600):
    final_arr, frame_data, step_count = sa.insertion_sort(arr.copy())
    fig_dict = fig_dict_generator(arr, frame_data, playspeed, "Insertion Sort")
    st.plotly_chart(fig_dict, width="stretch", config={"displayModeBar": False})

def print_merge(arr, playspeed=600):
    final_arr_np, frame_data, step_count = sa.merge_sort(arr.copy())
    fig_dict = fig_dict_generator(arr, frame_data, playspeed, "Merge Sort")
    st.plotly_chart(fig_dict, width="stretch", config={"displayModeBar": False})

def print_quick(arr, playspeed=600):
    final_arr_np, frame_data, step_count = sa.quick_sort(arr.copy())
    fig_dict = fig_dict_generator(arr, frame_data, playspeed, "Quick Sort")
    st.plotly_chart(fig_dict, width="stretch", config={"displayModeBar": False})