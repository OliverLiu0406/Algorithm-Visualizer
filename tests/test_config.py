def test_default_value(app_config):
    ac = app_config
    assert ac.get_arr_len() == 15
    assert ac.get_speed() == 600
    assert ac.get_arr() == []

def test_random_arr(app_config):
    ac = app_config
    assert len(ac.get_arr()) == 0
    ac.set_random_arr()
    assert len(ac.get_arr()) == 15

def test_set_arr_len(app_config):
    ac = app_config
    ac.set_arr_len(18)
    assert ac.get_arr_len() == 18
    #invalid number (<5 or >30)
    ac.set_arr_len(31)
    assert ac.get_arr_len() == 18 #should not change
    ac.set_arr_len(4)
    assert ac.get_arr_len() == 18 #should not change
    #edge case
    ac.set_arr_len(5)
    assert ac.get_arr_len() == 5 #edge case
    ac.set_arr_len(30)
    assert ac.get_arr_len() == 30 #edge case

def test_set_speed(app_config):
    ac = app_config
    ac.set_speed(1500)
    assert ac.get_speed() == 1500
    #invalid number (<100 or >2000)
    ac.set_speed(99)
    assert ac.get_speed() == 1500 #should not change
    ac.set_speed(2001)
    assert ac.get_speed() == 1500 #should not change
    #edge case
    ac.set_speed(100)
    assert ac.get_speed() == 100 #edge case
    ac.set_speed(2000)
    assert ac.get_speed() == 2000 #edge case