import cv2
import numpy as np

# Ask user for image path at runtime
image_path = input("Enter the full path to the image file: ").strip()

# Load the color image
image = cv2.imread(image_path)
if image is None:
    print(f"Error: Could not load {image_path}")
    exit()

# Step 1: Convert color image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Step 2: Show actual properties and ask for custom values
print(f"\nActual image properties:")
print(f"Height: {image.shape[0]} pixels")
print(f"Width: {image.shape[1]} pixels")
print(f"Channels: {image.shape[2]} (BGR color image)")
print(f"Actual grayscale range: min={gray.min()}, max={gray.max()}")
print(f"Actual grayscale shape: {gray.shape}")

print("\n--- Enter your custom grayscale values ---")
custom_min = int(input("Enter custom minimum grayscale value (0-255): "))
custom_max = int(input("Enter custom maximum grayscale value (0-255): "))

# Normalize the grayscale image to the custom range
gray_normalized = cv2.normalize(gray, None, custom_min, custom_max, cv2.NORM_MINMAX)

print(f"\nCustom grayscale values applied:")
print(f"Custom range: min={custom_min}, max={custom_max}")
print(f"Normalized image range: min={gray_normalized.min()}, max={gray_normalized.max()}")

# Step 4: Apply histogram equalization to the original grayscale
gray_equalized = cv2.equalizeHist(gray)

print(f"\nHistogram Equalization applied:")
print(f"Equalized image range: min={gray_equalized.min()}, max={gray_equalized.max()}")

# Step 5: Display all results for comparison
cv2.imshow(f"Original Color: {image_path.split('/')[-1]}", image)
cv2.imshow("Original Grayscale [0,255]", gray)
cv2.imshow(f"Custom Grayscale [{custom_min},{custom_max}]", gray_normalized)
cv2.imshow("Histogram Equalized Grayscale", gray_equalized)

print("\n" + "="*60)
print("COMPARISON ANALYSIS:")
print("="*60)
print("Original Grayscale:")
print(f"  - Range: {gray.min()} - {gray.max()}")
print(f"  - Contrast: {'Low' if gray.max() - gray.min() < 100 else 'Medium' if gray.max() - gray.min() < 200 else 'High'}")
print(f"  - Brightness: {'Dark' if gray.mean() < 85 else 'Medium' if gray.mean() < 170 else 'Bright'} (mean={gray.mean():.1f})")

print("\nHistogram Equalized:")
print(f"  - Range: {gray_equalized.min()} - {gray_equalized.max()} (always 0-255)")
print(f"  - Contrast: Enhanced (stretches histogram to full range)")
print(f"  - Brightness: Redistributed (mean={gray_equalized.mean():.1f})")

print("\nHISTOGRAM EQUALIZATION ANALYSIS:")
print("- Increases contrast by spreading out intensity values")
print("- Makes dark areas brighter and bright areas darker")
print("- Always produces 0-255 range regardless of input")
print("- May amplify noise in uniform areas")
print("- Not always desirable: can make natural images look unnatural")
print("- Drawback: Can create artifacts in areas with uniform intensity")

cv2.waitKey(0)
cv2.destroyAllWindows()

# Optional: Save grayscale for next steps
cv2.imwrite("peppers_gray.png", gray)


# Display the image
cv2.imshow(f"Loaded Image: {image_path.split('/')[-1]} (Color)", image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Get and report image properties
height, width, channels = image.shape




# Step 1: Apply histogram equalization
equalized = cv2.equalizeHist(gray)

# Step 2: Display original vs equalized
cv2.imshow("Original Grayscale", gray)
cv2.imshow("Histogram Equalized", equalized)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Step 3: Print comparison stats
print("=== Comparison ===")
print(f"Original - Range: [{gray.min()}, {gray.max()}]")
print(f"Equalized - Range: [{equalized.min()}, {equalized.max()}]")
print(f"Original shape: {gray.shape}, dtype: {gray.dtype}")
print(f"Equalized shape: {equalized.shape}, dtype: {equalized.dtype}")



print(f"Image Properties for {image_path.split('/')[-1]}:")
print(f"Height: {height} pixels")
print(f"Width: {width} pixels")
print(f"Channels: {channels } (BGR color image)")
print(f"Total pixels: {height * width}")
print(f"Shape: {image.shape}")
print(f"Data type: {image.dtype}")