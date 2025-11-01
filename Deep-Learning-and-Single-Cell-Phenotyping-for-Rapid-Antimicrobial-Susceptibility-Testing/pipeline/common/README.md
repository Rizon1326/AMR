# Common Utilities for AMR Deep Learning Pipeline

This directory contains common utility libraries updated for 2025 compatibility.

## Files Updated

### 1. gason.cpp & gason.h
- **Original**: JSON parser from github.com/vivkin/gason (January 10, 2016)
- **Updates for 2025**:
  - Fixed C++17 compatibility issues
  - Added `[[fallthrough]]` attribute to fix compiler warnings
  - Updated includes to use C++ standard headers (`<cstdlib>`, `<cstdint>`, etc.)
  - Modern C++ standards compliance

### 2. maskApi.c & maskApi.h
- **Original**: Microsoft COCO Toolbox v2.0 (2015)
- **Updates for 2025**:
  - Fixed misleading indentation warnings
  - Improved code formatting and readability
  - Fixed bit shift warnings with negative values
  - Added C++/C compatibility guards
  - Modern C11 standards compliance
  - Enhanced memory safety

## Compilation

Use the provided Makefile:

```bash
# Compile all utilities
make

# Run tests with strict compilation flags
make test

# Create static library
make libcommon.a

# Create shared library  
make libcommon.so

# Clean build artifacts
make clean
```

## Compatibility

- **C Standard**: C11 or later
- **C++ Standard**: C++17 or later
- **Compilers**: GCC 7+, Clang 5+
- **Operating Systems**: Linux, macOS, Windows (with appropriate compiler)

## Usage in Python/AI Projects

These utilities are commonly used by:
- COCO API Python bindings
- Mask R-CNN implementations
- Computer vision pipelines
- JSON parsing in C++ extensions

## Changes Made for 2025

1. **Fixed deprecation warnings** - All compiler warnings resolved
2. **Modern standards compliance** - Updated to C11/C++17
3. **Improved safety** - Better memory management patterns
4. **Enhanced portability** - Cross-platform compatibility
5. **Build system** - Added comprehensive Makefile

## No Breaking Changes

✅ All updates maintain **backward compatibility**
✅ API remains unchanged
✅ Existing Python bindings will continue to work
✅ Performance optimizations maintained

Your AMR AI project should have no issues with these updated files!
