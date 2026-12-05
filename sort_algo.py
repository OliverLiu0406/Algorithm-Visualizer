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

def bubble_sort(arr):
    swap_count = 0
    step_count = 0
    frame_data = []
    local_arr = arr.copy()
    frame_data.append(_init_arr_frame_generator(local_arr))

    #Bubble sorting
    for i in range(len(local_arr)):
        is_swaped = False
        for j in range(1, len(local_arr) - i):
            step_count += 1
            frame_data.append({
                                "data": [{
                                    "y": local_arr.copy(),
                                    "type": "bar",
                                    "marker": {"color": ["gold" if idx==j-1
                                                         else ("mediumseagreen" if idx in range(len(local_arr) - i, len(local_arr))
                                                         else "royalblue")
                                                         for idx in range(len(local_arr))]}
                                }],
                                "name": f"step_{step_count}"
                            })
            if local_arr[j-1] > local_arr[j]:
                swap_count += 1
                local_arr[j-1], local_arr[j] = local_arr[j], local_arr[j-1]
                is_swaped = True

        if not is_swaped:
            frame_data.append({
                "data": [{
                    "y": local_arr.copy(),
                    "type": "bar",
                    "marker": {"color": "limegreen"}
                }]
            })
            return local_arr, frame_data, swap_count, step_count
        
    return None, None, -1, -1

