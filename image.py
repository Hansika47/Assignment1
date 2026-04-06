import cv2
import matplotlib.pyplot as plt

# Load image
image = cv2.imread('input.jpeg')
print(image)
if image is None:
    print("Error: input.jpeg not found")
    exit()

# Convert to RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Crop
cropped = image_rgb[50:300, 50:300]

# Resize
resized = cv2.resize(image_rgb, (200, 200))

# Rotate
(h, w) = image_rgb.shape[:2]
center = (w // 2, h // 2)
matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image_rgb, matrix, (w, h))

# Display
plt.figure(figsize=(10,8))

plt.subplot(2,2,1)
plt.imshow(image_rgb)
plt.title("Original")

plt.subplot(2,2,2)
plt.imshow(cropped)
plt.title("Cropped")

plt.subplot(2,2,3)
plt.imshow(resized)
plt.title("Resized")

plt.subplot(2,2,4)
plt.imshow(rotated)
plt.title("Rotated")

plt.show()

# Save outputs
cv2.imwrite('cropped.jpeg', cv2.cvtColor(cropped, cv2.COLOR_RGB2BGR))
cv2.imwrite('resized.jpeg', cv2.cvtColor(resized, cv2.COLOR_RGB2BGR))
cv2.imwrite('rotated.jpeg', cv2.cvtColor(rotated, cv2.COLOR_RGB2BGR))