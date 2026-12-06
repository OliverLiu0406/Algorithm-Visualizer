import sort_algo as sa
import numpy as np

#sample_arr = [-5, 4, 3, 7, 1]
def test_bubble(sample_arr):
    sorted_arr, frame_data, step_count = sa.bubble_sort(sample_arr)
    assert sorted_arr == [-5, 1, 3, 4, 7]
    assert frame_data != None
    assert step_count != -1

def test_selection(sample_arr):
    sorted_arr, frame_data, step_count = sa.selection_sort(sample_arr)
    assert sorted_arr == [-5, 1, 3, 4, 7]
    assert frame_data != None
    assert step_count != -1

def test_insertion(sample_arr):
    sorted_arr, frame_data, step_count = sa.insertion_sort(sample_arr)
    assert sorted_arr == [-5, 1, 3, 4, 7]
    assert frame_data != None
    assert step_count != -1

def test_merge_sort(sample_arr):
    sorted_arr, frame_data, step_count = sa.merge_sort(sample_arr)
    assert np.array_equal(sorted_arr, [-5, 1, 3, 4, 7])
    assert frame_data != None
    assert step_count != -1

def tets_quick_sort(sample_arr):
    sorted_arr, frame_data, step_count = sa.quick_sort(sample_arr)
    assert sorted_arr == [-5, 1, 3, 4, 7]