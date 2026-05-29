# 1 basic import
import math
result = math.sqrt(25)
print(result)

# 2 from import
from math import sqrt, pi
result = sqrt(25)
r = 20
circle_area = pi * r **2
print(f"The sqrt is : {result}, The Circle Area is : {circle_area:.2f} ")

# import all items (generally discouraged)
from math import *
result = sqrt(50)
print(result)

# Inside a package
# from . import module_name       # Same directory
# from .subpackage import module  # Subpackage in same directory
# from .. import module_name  

# organized imports(PEP 8 style)
import os
import sys
from typing import List, Dict

# 2. Third-party imports
# import numpy as np
# import pandas as pd

# 3. Local application imports
# from .models import User
# from .utils import helper