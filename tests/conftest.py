import pytest
import numpy as np
from config import AppConfig

@pytest.fixture
def app_config():
    return AppConfig()

#generate a sample array with length 5
#after sorted it should be [-5, 1, 3, 4, 7]
@pytest.fixture
def sample_arr():
    return [-5, 4, 3, 7, 1]