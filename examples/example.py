import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import check_citations

print(check_citations('Water boils at 100C [2].', {1, 2}))


