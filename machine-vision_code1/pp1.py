import cv2
import os
import glob
import numpy as np

# Ask user for image path
image_path = input("Enter the full path to the image file: ").strip()

# Check if path is empty, use default
if not image_path:
    default_dir = "/Users/vivekdevarapalli/Documents/machine vision assignment 1"
    image_path = os.path.join(default_dir, "pepper.png")
    if not os.path.exists(image_path):
        # Fallback to finding any image
        exts = ("*.jpg", "*.jpeg", "*.png", "*.bmp", "*.tiff", "*.webp")
        files = []
        for e in exts:
            files.extend(glob.glob(os.path.join(default_dir, e)))
        if not files:
            print(f"No image files found in {default_dir}.")
            exit()
        image_path = files[0]

print(f"Using image: {image_path}")

# Load the image
image = cv2.imread(image_path)

# Check if image loaded correctly
if image is None:
    print("Error: could not read image. Check the file name and path.")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# ---- User Input for Parameters ----

# Translation parameters
print("\n--- Geometric Transformations ---")
tx = float(input("Enter translation X (pixels to shift right): "))
ty = float(input("Enter translation Y (pixels to shift down): "))

# Rotation parameters
angle = float(input("Enter rotation angle (degrees, positive=counter-clockwise): "))

# Binarization parameters
print("\n--- Binarization ---")
manual_T = int(input("Enter manual threshold value (0-255): "))

# Mean filter parameters
print("\n--- Mean Filtering ---")
kernel_size_small = int(input("Enter small kernel size (odd number): "))
kernel_size_large = int(input("Enter large kernel size (odd number): "))
kernel_small = (kernel_size_small, kernel_size_small)
kernel_large = (kernel_size_large, kernel_size_large)

# Gaussian filter parameters
print("\n--- Gaussian Filtering ---")
sigma_small = float(input("Enter small sigma value: "))
sigma_large = float(input("Enter large sigma value: "))

# Canny edge detection parameters
print("\n--- Canny Edge Detection ---")
low_thresh = int(input("Enter Canny low threshold: "))
high_thresh = int(input("Enter Canny high threshold: "))

# ---- Binarization using Otsu's method ----
otsu_T, binary_otsu = cv2.threshold(
    gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

print(f"Otsu threshold automatically determined: {otsu_T}")

# Manual threshold for comparison
_, binary_manual = cv2.threshold(gray, manual_T, 255, cv2.THRESH_BINARY)

# ---- Geometric Transformation: Translation ----
T = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])

print(f"Translation matrix used:\n{T}")

h, w = image.shape[:2]
translated = cv2.warpAffine(image, T, (w, h))

# ---- Geometric Transformation: Rotation ----
center = (w / 2, h / 2)
scale = 1.0
R = cv2.getRotationMatrix2D(center, angle, scale)

print(f"Rotation matrix used (angle={angle}°):\n{R}")

rotated = cv2.warpAffine(image, R, (w, h))

# ---- Image Filtering: Mean Filter ----
blur_3x3 = cv2.blur(gray, kernel_small)
blur_7x7 = cv2.blur(gray, kernel_large)

print(f"Applied mean filters with kernel sizes: {kernel_small} and {kernel_large}")

# ---- Image Filtering: Gaussian Filter ----
gauss_sigma1 = cv2.GaussianBlur(gray, ksize=(0, 0), sigmaX=sigma_small, sigmaY=sigma_small)
gauss_sigma4 = cv2.GaussianBlur(gray, ksize=(0, 0), sigmaX=sigma_large, sigmaY=sigma_large)

print(f"Applied Gaussian filters with sigma values: {sigma_small} and {sigma_large}")

# ---- Edge Detection: Canny Edge Detector ----
edges = cv2.Canny(gray, low_thresh, high_thresh)

print(f"Applied Canny edge detection with thresholds: low={low_thresh}, high={high_thresh}")

# ---- Display all results ----
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale", gray)
cv2.imshow(f"Binary (Otsu, T={int(otsu_T)})", binary_otsu)
cv2.imshow(f"Binary (Manual, T={manual_T})", binary_manual)
cv2.imshow(f"Translated (tx={tx}, ty={ty})", translated)
cv2.imshow(f"Rotated ({angle} degrees)", rotated)
cv2.imshow(f"Mean Filter {kernel_small}", blur_3x3)
cv2.imshow(f"Mean Filter {kernel_large}", blur_7x7)
cv2.imshow(f"Gaussian Filter (σ={sigma_small})", gauss_sigma1)
cv2.imshow(f"Gaussian Filter (σ={sigma_large})", gauss_sigma4)
cv2.imshow(f"Canny Edges (T={low_thresh},{high_thresh})", edges)

print("\n" + "="*50)
print("All processing complete! Close image windows to exit.")
print("="*50)

cv2.waitKey(0)
cv2.destroyAllWindows()