# Machine Vision Assignment 1 - Image Processing Suite

This repository contains three Python scripts for fundamental image processing operations using OpenCV. These scripts demonstrate various techniques in computer vision including binarization, geometric transformations, filtering, edge detection, and histogram equalization.

## Files Overview

### 1. `part-1.py` - Automated Image Processing Pipeline
This script performs a comprehensive set of image processing operations with predefined parameters.

**Features:**
- **Image Loading**: Accepts user input for image path or uses default location
- **Grayscale Conversion**: Converts color images to grayscale for processing
- **Binarization**: 
  - Otsu's automatic thresholding method
  - Manual fixed threshold (130) for comparison
- **Geometric Transformations**:
  - Translation: 40 pixels right, 60 pixels down
  - Rotation: 60° counter-clockwise around image center
- **Image Filtering**:
  - Mean filters with 3×3 and 7×7 kernels
  - Gaussian filters with σ=1.0 and σ=4.0
- **Edge Detection**: Canny edge detector (thresholds: 50, 150)
- **Output**: Displays all processed images in separate windows and saves filtered results

### 2. `pp1.py` - Interactive Image Processing
This script provides full user control over all processing parameters through interactive input.

**Features:**
- All features from `part-1.py` with user-defined parameters:
  - **Translation**: User specifies tx and ty values
  - **Rotation**: User specifies angle in degrees
  - **Manual Threshold**: User chooses threshold value (0-255)
  - **Mean Filter**: User selects small and large kernel sizes
  - **Gaussian Filter**: User defines small and large sigma values
  - **Canny Edge Detection**: User sets low and high thresholds
- Compares Otsu's automatic threshold with user's manual threshold
- Displays all results with labeled windows showing applied parameters

### 3. `qeu.py` - Histogram Equalization Analysis
This script focuses on grayscale conversion and histogram equalization with detailed analysis.

**Features:**
- **Image Properties Display**: Shows height, width, channels, and grayscale range
- **Custom Grayscale Normalization**: User defines custom min/max values
- **Histogram Equalization**: Applies histogram equalization for contrast enhancement
- **Comparative Analysis**:
  - Original grayscale vs. equalized comparison
  - Statistical analysis (min, max, mean, contrast levels)
  - Brightness assessment (dark/medium/bright)
- **Educational Output**:
  - Explains histogram equalization benefits
  - Discusses potential drawbacks and artifacts
  - When to use/avoid equalization
- **Output**: Saves grayscale image as `peppers_gray.png`

## Requirements

### Dependencies
```bash
pip install opencv-python numpy
```

**Required Libraries:**
- `opencv-python` (cv2) - Core image processing operations
- `numpy` - Numerical operations and matrix transformations
- `os` - File path operations
- `glob` - File pattern matching

### Python Version
- Python 3.6 or higher

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd machine-vision_code1
```

2. Install required packages:
```bash
pip install opencv-python numpy
```

## Usage

### Running part-1.py (Automated)
```bash
python part-1.py
```
- Enter image path when prompted, or press Enter to use default
- View all processed images in display windows
- Press any key to close windows

### Running pp1.py (Interactive)
```bash
python pp1.py
```
- Enter image path when prompted
- Follow prompts to input processing parameters:
  - Translation values (tx, ty)
  - Rotation angle
  - Manual threshold value
  - Kernel sizes for mean filters
  - Sigma values for Gaussian filters
  - Canny edge detection thresholds
- View results with applied parameters displayed

### Running qeu.py (Histogram Equalization)
```bash
python qeu.py
```
- Enter image path when prompted
- Input custom grayscale min/max values
- Compare original, normalized, and equalized results
- Read detailed analysis in terminal output

## Image Processing Techniques Explained

### Binarization
- **Otsu's Method**: Automatically determines optimal threshold by maximizing between-class variance
- **Manual Threshold**: User-defined threshold for comparison

### Geometric Transformations
- **Translation**: Shifts image by specified pixels using affine transformation matrix
- **Rotation**: Rotates image around center point using rotation matrix

### Image Filtering
- **Mean Filter**: Simple averaging filter for noise reduction (larger kernels = more blur)
- **Gaussian Filter**: Weighted averaging based on Gaussian distribution (larger σ = more blur)

### Edge Detection
- **Canny Edge Detector**: Multi-stage algorithm detecting edges using gradient analysis
  - Low threshold: Minimum gradient for edge candidates
  - High threshold: Strong edge confirmation threshold

### Histogram Equalization
- Redistributes pixel intensities to enhance contrast
- Stretches histogram to utilize full intensity range [0, 255]
- Benefits: Improves visibility in low-contrast images
- Drawbacks: May amplify noise, create artifacts, or make images look unnatural

## Output Files

Generated files (from `part-1.py`):
- `mean_3x3.png` - Mean filtered with 3×3 kernel
- `mean_7x7.png` - Mean filtered with 7×7 kernel
- `gaussian_sigma1.png` - Gaussian filtered with σ=1.0
- `gaussian_sigma4.png` - Gaussian filtered with σ=4.0
- `canny_edges.png` - Canny edge detection result
- `peppers_gray.png` - Grayscale image (from `qeu.py`)

## Default Parameters

### part-1.py
- Translation: tx=40, ty=60
- Rotation: 60°
- Manual threshold: 130
- Mean kernels: 3×3, 7×7
- Gaussian sigma: 1.0, 4.0
- Canny thresholds: 50, 150

## Tips for Best Results

1. **Image Selection**: Use images with clear features for better demonstration
2. **Parameter Tuning** (pp1.py):
   - Start with small translation values (20-50 pixels)
   - Rotation angles: 30-90° show clear effects
   - Thresholds: Adjust based on image brightness
   - Kernel sizes: Must be odd numbers (3, 5, 7, 9, etc.)
   - Sigma values: 1-5 for typical applications
3. **Histogram Equalization**: Most effective on low-contrast images

## Troubleshooting

- **"Error: could not read image"**: Check file path and image format
- **No image files found**: Ensure images exist in the specified directory
- **Kernel size error**: Ensure kernel sizes are odd positive integers
- **Window display issues**: Press any key to close windows before exiting

## Educational Purpose

These scripts are designed for educational purposes to demonstrate fundamental computer vision concepts:
- Image transformation matrices
- Filtering techniques and their effects
- Threshold selection methods
- Edge detection principles
- Histogram manipulation

## License

This project is created for educational purposes as part of a Machine Vision course assignment.

## Author

Created for Machine Vision Assignment 1

---

**Note**: Default directory is set to `/Users/vivekdevarapalli/Documents/machine vision assignment 1`. Update paths as needed for your system.
