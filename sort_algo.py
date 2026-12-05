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

def _sort_complete_frame(arr, frame_data, step_count):
    frame_data.append({
                        "data": [{
                            "y": arr.copy(),
                            "type": "bar",
                            "marker": {"color": "limegreen"}
                        }],
                        "name": f"step_{step_count+1}"
                    })


def bubble_sort(raw_arr):
    if len(raw_arr) == 0:
        return None, None, -1
    else:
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
                    arr[j-1], arr[j] = arr[j], arr[j-1]
                    is_swaped = True

            if not is_swaped:
                _sort_complete_frame(arr, frame_data, step_count)
                return arr, frame_data, step_count

def selection_sort(raw_arr):
    if len(raw_arr) == 0:
        return None, None, -1
    else:
        arr = raw_arr.copy()
        step_count = 0
        frame_data = []
        frame_data.append(_init_arr_frame_generator(arr))

        for i in range(len(arr)-1):
            min_index = i
            for j in range(i+1, len(arr)):
                step_count += 1
                frame_data.append({
                                "data": [{
                                    "y": arr.copy(),
                                    "type": "bar",
                                    "marker": {"color": ["mediumturquoise" if idx==min_index
                                                            else ("mediumseagreen" if idx in range(0, i)
                                                            else "orange" if idx==j
                                                            else "royalblue")
                                                            for idx in range(len(arr))]}
                                }],
                                "name": f"step_{step_count}"
                            })
                if arr[j] < arr[min_index]:
                    min_index = j
            if min_index != i:
                arr[i], arr[min_index] = arr[min_index], arr[i]
        _sort_complete_frame(arr, frame_data, step_count)
        return arr, frame_data, step_count

def insertion_sort(raw_arr):
    if len(raw_arr) == 0:
        return None, None, -1
    else:
        arr = raw_arr.copy()
        step_count = 0
        frame_data = []
        frame_data.append(_init_arr_frame_generator(arr))

        for i in range(1, len(arr)):
           j = i
           while j > 0 and arr[j-1] > arr[j]:
                step_count += 1
                frame_data.append({
                                "data": [{
                                    "y": arr.copy(),
                                    "type": "bar",
                                    "marker": {"color": ["gold" if idx==j
                                                            else ("mediumseagreen" if idx in range(0, i)
                                                            else "royalblue")
                                                            for idx in range(len(arr))]}
                                }],
                                "name": f"step_{step_count}"
                            })
                arr[j-1], arr[j] = arr[j], arr[j-1]
                j -= 1

        _sort_complete_frame(arr, frame_data, step_count)
        return arr, frame_data, step_count