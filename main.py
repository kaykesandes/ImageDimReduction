import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("sample1.jpg")
img = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
img = img.tolist()

def rgb_to_gray(image):
    # Fórmula padrão: 0.299*R + 0.587*G + 0.114*B
    return np.dot(image[..., :3], [0.299, 0.587, 0.114]).astype(np.uint8)

def manual_threshold(img_gray, thresh=128, max_value=255):
    # Aplica binarização manual
    img_bin = np.where(img_gray > thresh, max_value, 0).astype(np.uint8)
    return img_bin

def compare(original, manipulated_bin, manipulated_cin, title_1='Original', title_2="Img Binarizada", title_3="Img Cinza"):
    plt.figure(figsize=(15, 8))
    
    plt.subplot(1, 3, 1)
    plt.title(title_1)
    plt.imshow(original)
    
    plt.subplot(1, 3, 2)
    plt.title(title_2)
    plt.imshow(manipulated_bin, cmap='gray')
    
    plt.subplot(1, 3, 3)
    plt.title(title_3)
    plt.imshow(manipulated_cin, cmap='gray')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Exemplo de manipulação: converter para cinza e binarizar
    img_gray_manual = rgb_to_gray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    img_bin_manual = manual_threshold(img_gray_manual, 128, 255)
    compare(img, img_bin_manual, img_gray_manual)