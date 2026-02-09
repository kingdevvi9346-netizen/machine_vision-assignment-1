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








# ---- Binarization using Otsu's method ----
otsu_T, binary_otsu = cv2.threshold(
    gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
)

print(f"Otsu threshold value used: {otsu_T}")

# ---- (Optional) manual fixed threshold for comparison ----
manual_T = 130
_, binary_manual = cv2.threshold(gray, manual_T, 255, cv2.THRESH_BINARY)







# ---- Geometric Transformation: Translation ----


# Translation amounts
tx = 40   # shift 40 pixels to the right
ty = 60   # shift 60 pixels down

# 1. Define the 2×3 translation matrix
T = np.float32([
    [1, 0, tx],
    [0, 1, ty]
])

print(f"Translation matrix used:\n{T}")

# 2. Apply translation
h, w = image.shape[:2]
translated = cv2.warpAffine(image, T, (w, h))




# ---- Geometric Transformation: Rotation ----
# 1. Get image center
h, w = image.shape[:2]
center = (w / 2, h / 2)

# 2. Define rotation matrix for 60 degrees about the image center
angle = 60          # positive = counter-clockwise
scale = 1.0         # no scaling
R = cv2.getRotationMatrix2D(center, angle, scale)

print(f"Rotation matrix used (angle={angle}°):\n{R}")

# 3. Apply rotation
rotated = cv2.warpAffine(image, R, (w, h))





# ---- Image Filtering: Mean Filter ----
# Apply mean filters with two kernel sizes for comparison
kernel_small = (3, 3)
kernel_large = (7, 7)

blur_3x3 = cv2.blur(gray, kernel_small)   # mean filter 3x3
blur_7x7 = cv2.blur(gray, kernel_large)   # mean filter 7x7

print(f"Applied mean filters with kernel sizes: {kernel_small} and {kernel_large}")

# Save filtered images
cv2.imwrite("mean_3x3.png", blur_3x3)
cv2.imwrite("mean_7x7.png", blur_7x7)




# ---- Image Filtering: Gaussian Filter ----
# Apply Gaussian filters with different sigma values for comparison
sigma_small = 1.0
sigma_large = 4.0

# ksize=(0,0) lets OpenCV automatically determine kernel size from sigma
gauss_sigma1 = cv2.GaussianBlur(gray, ksize=(0, 0), sigmaX=sigma_small, sigmaY=sigma_small)
gauss_sigma4 = cv2.GaussianBlur(gray, ksize=(0, 0), sigmaX=sigma_large, sigmaY=sigma_large)

print(f"Applied Gaussian filters with sigma values: {sigma_small} and {sigma_large}")

# Save filtered images
cv2.imwrite("gaussian_sigma1.png", gauss_sigma1)
cv2.imwrite("gaussian_sigma4.png", gauss_sigma4)




# ---- Edge Detection: Canny Edge Detector ----
# Apply Canny edge detection to the grayscale image
low_thresh = 50
high_thresh = 150

edges = cv2.Canny(gray, low_thresh, high_thresh)

print(f"Applied Canny edge detection with thresholds: low={low_thresh}, high={high_thresh}")

# Save edge detection result
cv2.imwrite("canny_edges.png", edges)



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

cv2.waitKey(0)
cv2.destroyAllWindows()

