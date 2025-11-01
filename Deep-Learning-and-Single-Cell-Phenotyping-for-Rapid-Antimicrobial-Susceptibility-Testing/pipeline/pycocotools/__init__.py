"""
Microsoft COCO Toolbox - Updated for 2025
==========================================

Python API for the Microsoft COCO dataset.
Updated for Python 3.7+ compatibility.

Author: tylin (original), updated for 2025 compatibility
"""

__author__ = 'tylin'
__version__ = '2.0.2025'

# Version check
import sys
if sys.version_info < (3, 7):
    raise RuntimeError("Python 3.7 or higher is required")

# Import main modules
from .coco import COCO
from .cocoeval import COCOeval
from . import mask
