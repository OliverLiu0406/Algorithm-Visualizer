from enum import Enum
import numpy as np
import streamlit as st

class FrameType(Enum):
    INIT = 'init'
    SEGMENT = 'segment'
    COMPLETE = 'complete'

def _frame_data_generator(arr, frame_data, frame_type: FrameType, step_count=0, color_list=None, description=None):
    if frame_type==FrameType.SEGMENT and color_list==None:
        return
    frame_data.append({
            "data": [{
                "y": arr.copy(),
                "type": "bar",
                "marker": {"color": "royalblue" if frame_type==FrameType.INIT
                           else("mediumaquamarine" if frame_type==FrameType.COMPLETE
                           else(color_list))
                           },
                "text": arr.copy(),
                "textposition": "outside"
                }],
            "name": f"step_{step_count+1}" if frame_type==FrameType.COMPLETE else f"step_{step_count}",
            "layout":{
                "title":{"text":f"{description if description!=None else ""}"}
            }
        })

def bubble_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    
    step_count = 0
    frame_data = []
    _frame_data_generator(arr, frame_data, FrameType.INIT)

    for i in range(len(arr)):
        is_swaped = False
        for j in range(1, len(arr) - i):
            step_count += 1
            _frame_data_generator(arr, frame_data, FrameType.SEGMENT,step_count,
                                    ["gold" if idx==j-1
                                    else ("mediumseagreen" if idx in range(len(arr) - i, len(arr))
                                    else "royalblue")
                                    for idx in range(len(arr))],
                                    f"Compare {arr[j-1]:.0f} and {arr[j]:.0f} {": Swap" if arr[j-1]>arr[j] else ""}")
            if arr[j-1] > arr[j]:
                arr[j-1], arr[j] = arr[j], arr[j-1]
                is_swaped = True

        if not is_swaped:
            _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
            return arr, frame_data, step_count

def selection_sort(arr):
    if len(arr) == 0:
        return None, None, -1

    step_count = 0
    frame_data = []
    _frame_data_generator(arr, frame_data, FrameType.INIT)

    for i in range(len(arr)-1):
        min_index = i
        for j in range(i+1, len(arr)):
            step_count += 1
            _frame_data_generator(arr, frame_data, FrameType.SEGMENT, step_count,
                                    ["mediumturquoise" if idx==min_index
                                    else ("mediumseagreen" if idx in range(0, i)
                                    else "orange" if idx==j
                                    else "royalblue")
                                    for idx in range(len(arr))],
                                    f"Current minimum: {arr[min_index]:.0f}")
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
    _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
    return arr, frame_data, step_count

def insertion_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    
    step_count = 0
    frame_data = []
    _frame_data_generator(arr, frame_data, FrameType.INIT)

    for i in range(1, len(arr)):
        j = i
        while j > 0 and arr[j-1] > arr[j]:
            step_count += 1
            _frame_data_generator(arr, frame_data, FrameType.SEGMENT, step_count,
                                    ["gold" if idx==j
                                    else ("mediumseagreen" if idx in range(0, i)
                                    else "royalblue")
                                    for idx in range(len(arr))],
                                    f"Insert {arr[j]:.0f} to its correct position")
            arr[j-1], arr[j] = arr[j], arr[j-1]
            j -= 1

    _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
    return arr, frame_data, step_count

def merge(left, right, frame_data, step_count_dict, segment_range):
    current_full_array = st.session_state.merge_arr
    merged_arr = np.concatenate((left, right))
    left_current_index = 0
    right_current_index = 0
    for i in range(len(left) + len(right)):
        step_count_dict["step_count"] += 1
        _frame_data_generator(current_full_array, frame_data, FrameType.SEGMENT, step_count_dict["step_count"],
                                ["lightsalmon" if idx in range(segment_range["start"],segment_range["start"]+len(left))
                                else "lightskyblue" if idx in range(segment_range["start"]+len(left),segment_range["end"]+1)
                                else "darkgray"
                                for idx in range(len(current_full_array))],
                                f"Left: {left[left_current_index:]}, Right: {
                                right[right_current_index:]}, take {(left[left_current_index] if right_current_index >= len(right)
                                                                    or (left_current_index < len(left) and left[left_current_index]
                                                                        <= right[right_current_index]) else right[right_current_index]):.0f}")

        if right_current_index >= len(right) or (left_current_index < len(left) and left[left_current_index] <= right[right_current_index]):
            merged_arr[i] = left[left_current_index]
            left_current_index += 1
        elif left_current_index >= len(left) or (right_current_index < len(right) and left[left_current_index] > right[right_current_index]):
            merged_arr[i] = right[right_current_index]
            right_current_index += 1
        current_full_array[segment_range["start"]:segment_range["end"]+1] = merged_arr
    return merged_arr

def merge_sort_helper(arr, frame_data, step_count_dict, total_length, segment_range):
    current_full_array = st.session_state.merge_arr
    if len(arr) <= 1:
        return arr
    mid_index = len(arr) // 2

    step_count_dict["step_count"] += 1
    _frame_data_generator(current_full_array, frame_data, FrameType.SEGMENT, step_count_dict["step_count"],
                            ["lightsalmon" if idx in range(segment_range["start"],segment_range["start"]+mid_index)
                            else ("skyblue" if idx in range(segment_range["start"]+mid_index,segment_range["end"]+1)
                            else("darkgray")
                            )for idx in range(len(current_full_array))],
                            f"Split between {arr[mid_index-1]:.0f} and {arr[mid_index]:.0f}")

    left = merge_sort_helper(arr[:mid_index], frame_data, step_count_dict, total_length, {"start": segment_range["start"], "end": segment_range["start"]+mid_index-1})
    right = merge_sort_helper(arr[mid_index:], frame_data, step_count_dict, total_length, {"start": segment_range["start"]+mid_index, "end": segment_range["end"]})
    return merge(left, right, frame_data, step_count_dict, segment_range)

def merge_sort(arr):
    if len(arr) == 0:
        return None, None, -1

    if "merge_arr" not in st.session_state:
        st.session_state.merge_arr = arr.copy()

    step_count_dict = {"step_count": 0}
    frame_data = []
    _frame_data_generator(arr, frame_data, FrameType.INIT)

    sorted_arr = merge_sort_helper(arr, frame_data, step_count_dict, len(arr), {"start":0, "end":len(arr)-1})

    _frame_data_generator(sorted_arr, frame_data, FrameType.COMPLETE, step_count_dict["step_count"])

    if "merge_arr" in st.session_state:
        del st.session_state.merge_arr
    return sorted_arr, frame_data, step_count_dict["step_count"]  

def partition(arr, step_count_dict, frame_data, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        step_count_dict["step_count"] += 1
        _frame_data_generator(arr, frame_data, FrameType.SEGMENT, step_count_dict["step_count"],
                              ["gold" if idx==high
                               else "orange" if idx == j
                               else "skyblue" if idx in range(low, i+1)
                               else "lightsalmon" if idx in range(i+1, j)
                               else "royalblue" if idx in range(j, high)
                               else "darkgray"
                               for idx in range(len(arr))],
                               f"Pivot: {arr[high]:.0f}, i: {f"{arr[i]:.0f}" if i != -1 else -1}, j: {arr[j]:.0f}")
        if arr[j] <= pivot:
            i += 1
            arr[j], arr[i] = arr[i], arr[j]
    i += 1
    arr[high], arr[i] = arr[i], arr[high]
    return i

def quick_sort_helper(arr, step_count_dict, frame_data, low=0, high=None):
    if len(arr) == 0:
        return
    elif high == None:
        high = len(arr) - 1
    if low < high:
        pivot = partition(arr, step_count_dict, frame_data, low, high)
        quick_sort_helper(arr, step_count_dict, frame_data, low, pivot-1)
        quick_sort_helper(arr, step_count_dict, frame_data, pivot+1, high)
    return arr.copy()

def quick_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    step_count_dict = {"step_count": 0}
    frame_data = []
    _frame_data_generator(arr, frame_data, FrameType.INIT)
    sorted_arr = quick_sort_helper(arr, step_count_dict, frame_data)
    _frame_data_generator(sorted_arr, frame_data, FrameType.COMPLETE, step_count_dict["step_count"])
    return sorted_arr, frame_data, step_count_dict["step_count"]