from setuptools import setup, Extension
import numpy as np

# To compile and install locally run "python setup.py build_ext --inplace"
# To install library to Python site-packages run "python setup.py build_ext install"
# Updated for 2025 compatibility

ext_modules = [
    Extension(
        'pycocotools._mask',
        sources=['../common/maskApi.c', './_mask.pyx'],
        include_dirs=[np.get_include(), '../common'],
        language='c'
    )
]

setup(
    name='pycocotools',
    packages=['pycocotools'],
    package_dir={'pycocotools': '.'},
    install_requires=[
        'setuptools>=40.0',
        'cython>=0.29.0',
        'matplotlib>=3.0.0',
        'numpy>=1.18.0'
    ],
    python_requires='>=3.7',
    version='2.0.2025',
    description='Official APIs for the MS-COCO dataset - Updated for 2025',
    url='http://github.com/cocodataset/cocoapi',
    ext_modules=ext_modules,
    zip_safe=False
)