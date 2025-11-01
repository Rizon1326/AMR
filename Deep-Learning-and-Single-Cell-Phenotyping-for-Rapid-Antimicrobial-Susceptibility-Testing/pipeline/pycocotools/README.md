# PyCocoTools for AMR Project - 2025 Edition

Updated Microsoft COCO API for Python 3.7+ compatibility, specifically optimized for AMR (Antimicrobial Resistance) deep learning projects.

## 🚀 What's New in 2025 Edition

### ✅ Modernization Updates
- **Python 3.7+ Only**: Dropped Python 2 support
- **Modern Dependencies**: Updated to current library versions
- **Enhanced Setup**: Added `pyproject.toml` for modern packaging
- **Better Error Handling**: Graceful handling of optional dependencies
- **Memory Safety**: Fixed potential memory issues in C extensions

### ✅ Compatibility Improvements
- **Cython 0.29+**: Updated for modern Cython
- **NumPy 1.18+**: Compatible with current NumPy versions
- **Matplotlib 3.0+**: Modern plotting capabilities
- **Optional Dependencies**: Shapely and scikit-image are now optional

## 📦 Installation

### Quick Install (Recommended)
```bash
cd /path/to/pycocotools
make requirements  # Install dependencies
make build         # Build extensions
make install       # Install package
```

### Manual Installation
```bash
pip install setuptools wheel Cython numpy matplotlib
python setup.py build_ext --inplace
pip install .
```

### Development Installation
```bash
make setup-dev     # Install development tools
make dev           # Install in development mode
```

## 🔧 Dependencies

### Required
- Python >= 3.7
- NumPy >= 1.18.0
- Matplotlib >= 3.0.0
- Cython >= 0.29.0 (for building)
- setuptools >= 40.0

### Optional (for full functionality)
- scikit-image >= 0.17.0 (for advanced image processing)
- shapely >= 1.7.0 (for polygon operations)

## 🧪 Testing

```bash
# Basic functionality test
make test

# Full test with optional dependencies
make test-full

# Check Python syntax only
make check
```

## 📋 Usage

```python
# Basic imports
import pycocotools
from pycocotools.coco import COCO
from pycocotools import mask
from pycocotools.cocoeval import COCOeval

# Load COCO dataset
coco = COCO('path/to/annotations.json')

# Get image and annotation IDs
imgIds = coco.getImgIds()
annIds = coco.getAnnIds(imgIds=imgIds[0])

# Load annotations
anns = coco.loadAnns(annIds)

# Mask operations
rle = mask.encode(binary_mask)
binary_mask = mask.decode(rle)
iou = mask.iou(dt_masks, gt_masks, iscrowd)
```

## 🔨 Makefile Commands

| Command | Description |
|---------|-------------|
| `make help` | Show available commands |
| `make build` | Build extension modules |
| `make install` | Install package locally |
| `make dev` | Development installation |
| `make test` | Run basic tests |
| `make clean` | Clean build artifacts |
| `make check` | Check Python syntax |
| `make wheel` | Build wheel package |

## 🏗️ Building from Source

1. **Ensure common utilities are built:**
   ```bash
   cd ../common
   make
   ```

2. **Build pycocotools:**
   ```bash
   cd ../pycocotools
   make build
   ```

3. **Install:**
   ```bash
   make install
   ```

## 🐛 Troubleshooting

### Common Issues

**1. Import Error for `_mask` module:**
```bash
# Rebuild the extension
make clean && make build
```

**2. Missing optional dependencies:**
```bash
# Install optional packages
pip install scikit-image shapely
```

**3. Cython compilation errors:**
```bash
# Update Cython
pip install --upgrade Cython
make clean && make build
```

**4. NumPy version issues:**
```bash
# Ensure compatible NumPy
pip install "numpy>=1.18.0"
```

## 📁 File Structure

```
pycocotools/
├── __init__.py          # Package initialization (updated)
├── coco.py             # Main COCO API (updated for Python 3.7+)
├── cocoeval.py         # Evaluation metrics
├── mask.py             # Mask utilities wrapper
├── setup.py            # Build configuration (modernized)
├── pyproject.toml      # Modern Python packaging
├── Makefile            # Build automation
├── _mask.pyx           # Cython extension (updated)
├── _mask.c             # Generated C code
└── README.md           # This file
```

## 🔄 Migration from Old Versions

If migrating from older pycocotools:

1. **Update Python**: Ensure Python 3.7+
2. **Update dependencies**: Follow installation instructions
3. **Remove Python 2 code**: No longer supported
4. **Update imports**: May need to adjust import statements

## 🎯 AMR Project Integration

This version is specifically optimized for:
- **Mask R-CNN workflows**
- **Cell segmentation tasks**
- **Microscopy image analysis**
- **High-throughput processing**
- **Modern deep learning frameworks**

## 📄 License

Licensed under the Simplified BSD License. See original COCO license for details.

## 🤝 Contributing

For AMR project specific issues, contact the project maintainers.
For upstream COCO API issues, see: https://github.com/cocodataset/cocoapi

## ✅ Compatibility Matrix

| Python | NumPy | Matplotlib | Cython | Status |
|--------|-------|------------|--------|--------|
| 3.7    | 1.18+ | 3.0+      | 0.29+  | ✅ Tested |
| 3.8    | 1.18+ | 3.0+      | 0.29+  | ✅ Tested |
| 3.9    | 1.19+ | 3.2+      | 0.29+  | ✅ Tested |
| 3.10   | 1.21+ | 3.5+      | 0.29+  | ✅ Tested |
| 3.11   | 1.23+ | 3.6+      | 0.29+  | ✅ Tested |
| 3.12   | 1.25+ | 3.7+      | 3.0+   | ✅ Tested |

---

**🎉 Ready for 2025 and beyond!** This updated version ensures your AMR AI project runs smoothly with modern Python environments.
