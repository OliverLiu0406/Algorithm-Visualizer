import sort_algo as sa

def test_bubble(sample_arr):
    sorted_arr, frame_data, swap_count, step_count = sa.bubble_sort(sample_arr)
    assert sorted_arr == [-5, 1, 3, 4, 7]
    assert frame_data != None
    assert swap_count != -1
    assert step_count != -1