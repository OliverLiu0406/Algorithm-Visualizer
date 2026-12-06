from enum import Enum

class FrameType(Enum):
    INIT = 'init'
    SEGMENT = 'segment'
    COMPLETE = 'complete'

def _frame_data_generator(arr, frame_data, frame_type: FrameType, step_count=0, color_list=None):
    if frame_type==FrameType.SEGMENT and color_list==None:
        return
    frame_data.append({
            "data": [{
                "y": arr.copy(),
                "type": "bar",
                "marker": {"color": "royalblue" if frame_type==FrameType.INIT
                           else("limegreen" if frame_type==FrameType.COMPLETE
                           else(color_list))
                           }
            }],
            "name": f"step_{step_count+1}" if frame_type==FrameType.COMPLETE else f"step_{step_count}"
        })

def bubble_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    else:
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
                                     for idx in range(len(arr))])
                if arr[j-1] > arr[j]:
                    arr[j-1], arr[j] = arr[j], arr[j-1]
                    is_swaped = True

            if not is_swaped:
                _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
                return arr, frame_data, step_count

def selection_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    else:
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
                                     for idx in range(len(arr))])
                if arr[j] < arr[min_index]:
                    min_index = j
            if min_index != i:
                arr[i], arr[min_index] = arr[min_index], arr[i]
        _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
        return arr, frame_data, step_count

def insertion_sort(arr):
    if len(arr) == 0:
        return None, None, -1
    else:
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
                                     for idx in range(len(arr))])
                arr[j-1], arr[j] = arr[j], arr[j-1]
                j -= 1

        _frame_data_generator(arr, frame_data, FrameType.COMPLETE,step_count)
        return arr, frame_data, step_count

def merge(left, right):
    result = []
    left_current_index = 0
    right_current_index = 0
    for i in range(len(left) + len(right)):
        if right_current_index >= len(right) or (left_current_index < len(left) and left[left_current_index] <= right[right_current_index]):
            result.append(left[left_current_index])
            left_current_index += 1
        elif left_current_index >= len(left) or (right_current_index < len(right) and left[left_current_index] > right[right_current_index]):
            result.append(right[right_current_index])
            right_current_index += 1
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid_index = len(arr) // 2
    left = merge_sort(arr[:mid_index])
    right = merge_sort(arr[mid_index:])
    return merge(left, right)