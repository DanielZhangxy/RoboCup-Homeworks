import cv2
import numpy as np
import matplotlib.pyplot as plt

def generate_gaussian_kernel(ksize, sigma):
    center = ksize // 2  # 核的中心坐标
    kernel = np.zeros((ksize, ksize), dtype=np.float32)
    for i in range(ksize):
        for j in range(ksize):
            x = i - center
            y = j - center
            kernel[i, j] = np.exp(-(x ** 2 + y ** 2) / (2 * sigma ** 2)) / (2 * np.pi * sigma ** 2)
    kernel /= kernel.sum()
    return kernel


def get_opencv_gaussian_kernel(ksize, sigma):
    kernel_1d = cv2.getGaussianKernel(ksize, sigma)
    return kernel_1d @ kernel_1d.T


def visualize_gaussian_kernels():

    params = [(3, 1), (5, 2), (7, 3)]
    fig, axes = plt.subplots(len(params), 2, figsize=(10, 12))

    for idx, (ksize, sigma) in enumerate(params):

        my_kernel = generate_gaussian_kernel(ksize, sigma)
        ax1 = axes[idx, 0]
        im1 = ax1.imshow(my_kernel, cmap='viridis')
        ax1.set_title(f'手动核\nSize={ksize}, σ={sigma}')
        fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

        cv_kernel = get_opencv_gaussian_kernel(ksize, sigma)
        ax2 = axes[idx, 1]
        im2 = ax2.imshow(cv_kernel, cmap='viridis')
        ax2.set_title(f'OpenCV核\nSize={ksize}, σ={sigma}')
        fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

    plt.tight_layout()
    plt.savefig('gaussian_kernel_comparison.png')
    plt.close()

def padding(image, pad_size, pad_type='replicate'):
    H, W = image.shape
    padded = np.zeros((H + 2 * pad_size, W + 2 * pad_size), dtype=image.dtype)
    padded[pad_size:pad_size + H, pad_size:pad_size + W] = image  # 中间填原图

    if pad_type == 'replicate':
        padded[:pad_size, pad_size:pad_size + W] = image[0:1, :]
        padded[pad_size + H:, pad_size:pad_size + W] = image[-1:, :]
        padded[:, :pad_size] = padded[:, pad_size:pad_size + 1]
        padded[:, pad_size + W:] = padded[:, pad_size + W - 1:pad_size + W]

    return padded


def visualize_padding():
    img = cv2.imread('test_img2.tif')
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    pad_size = 20

    replicate_pad = padding(img_gray, pad_size, 'replicate')
    zero_pad = padding(img_gray, pad_size, 'zero')

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    axes[0].imshow(img_gray, cmap='gray'), axes[0].set_title('ori'), axes[0].axis('off')
    axes[1].imshow(replicate_pad, cmap='gray'), axes[1].set_title('edge padding'), axes[1].axis('off')
    axes[2].imshow(zero_pad, cmap='gray'), axes[2].set_title('no padding'), axes[2].axis('off')

    plt.tight_layout()
    plt.savefig('padding_result.png')
    plt.close()


def convolve(image, kernel, pad_type='replicate'):
    H, W = image.shape
    ksize = kernel.shape[0]
    pad_size = ksize // 2
    padded = padding(image, pad_size, pad_type)  # 先填充

    filtered = np.zeros_like(image, dtype=np.float32)
    for i in range(H):
        for j in range(W):
            filtered[i, j] = np.sum(padded[i:i + ksize, j:j + ksize] * kernel)

    return np.clip(filtered, 0, 255).astype(np.uint8)


def visualize_gaussian_blur():
    img = cv2.imread('test_img2.tif')
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur_params = [(3, 1), (5, 2), (7, 3)]

    fig, axes = plt.subplots(1, len(blur_params) + 1, figsize=(20, 5))
    axes[0].imshow(img_gray, cmap='gray'), axes[0].set_title('ori'), axes[0].axis('off')

    for idx, (ksize, sigma) in enumerate(blur_params):
        kernel = generate_gaussian_kernel(ksize, sigma)
        blurred = convolve(img_gray, kernel)
        axes[idx + 1].imshow(blurred, cmap='gray')
        axes[idx + 1].set_title(f'ker Size={ksize}, σ={sigma}'), axes[idx + 1].axis('off')

    plt.tight_layout()
    plt.savefig('gaussian_blur_result.png')
    plt.close()

def main():
    if not cv2.haveImageReader('test_img2.tif'):
        return

    visualize_gaussian_kernels()
    visualize_padding()
    visualize_gaussian_blur()


if __name__ == "__main__":
    main()