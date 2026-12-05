import random
import numpy as np

class AppConfig:
    def __init__(self):
        self.arr_len = 15
        self.arr = []
        self.play_speed = 600

    def set_arr_len(self, new_len):
        if new_len >= 5 and new_len <= 30:
            self.arr_len = int(new_len)

    def set_speed(self,new_speed):
        if new_speed >= 100 and new_speed <= 2000:
            self.play_speed = new_speed

    def _random_arr(self):
        arr = np.empty(self.arr_len)
        for i in range(self.arr_len):
            arr[i] = random.randint(1,100)
        return arr

    def set_random_arr(self):
        self.arr = self._random_arr()

    def get_arr_len(self):
        return self.arr_len
    
    def get_speed(self):
        return self.play_speed

    def get_arr(self):
        return self.arr

    def set_costom_arr(self, list): 
        if len(list) != self.arr_len:
            return
        else:
            new_arr = []
            for i in range(len(list)): 
                new_arr[i] = list[i]
            self.arr = new_arr
            


config = AppConfig()