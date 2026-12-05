import numpy as np

def _init_arr_frame_generator(arr):
    initial_frame = {
        "data": [{
            "y": arr.copy(),
            "type": "bar",
            "marker": {"color": "royalblue"}
        }],
        "name": "step_0"
    }
    return initial_frame

def bubble_sort(raw_arr):
    swap_count = 0
    step_count = 0
    frame_data = []
    arr = raw_arr.copy()
    frame_data.append(_init_arr_frame_generator(arr))

    for i in range(len(arr)):
        is_swaped = False
        for j in range(1, len(arr) - i):
            step_count += 1
            frame_data.append({
                                "data": [{
                                    "y": arr.copy(),
                                    "type": "bar",
                                    "marker": {"color": ["gold" if idx==j-1
                                                         else ("mediumseagreen" if idx in range(len(arr) - i, len(arr))
                                                         else "royalblue")
                                                         for idx in range(len(arr))]}
                                }],
                                "name": f"step_{step_count}"
                            })
            if arr[j-1] > arr[j]:
                swap_count += 1
                arr[j-1], arr[j] = arr[j], arr[j-1]
                is_swaped = True

        if not is_swaped:
            frame_data.append({
                "data": [{
                    "y": arr.copy(),
                    "type": "bar",
                    "marker": {"color": "limegreen"}
                }]
            })
            return arr, frame_data, swap_count, step_count
        
    return None, None, -1, -1

