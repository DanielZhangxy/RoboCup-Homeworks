import cv2
import numpy as np
import matplotlib.pyplot as plt


def sobel_filter(img_gray):
    sobel_x = np.array([[1, 2, 1], [0, 0, 0], [-1, -2, -1]], dtype=np.float32)
    sobel_y = np.array([[1, 0, -1], [2, 0, -2], [1, 0, -1]], dtype=np.float32)

    h, w = img_gray.shape
    Ix = np.zeros_like(img_gray, dtype=np.float32)
    Iy = np.zeros_like(img_gray, dtype=np.float32)

    for i in range(1, h - 1):
        for j in range(1, w - 1):
            Ix[i, j] = np.sum(img_gray[i - 1:i + 2, j - 1:j + 2] * sobel_x)
            Iy[i, j] = np.sum(img_gray[i - 1:i + 2, j - 1:j + 2] * sobel_y)

    grad_mag = np.sqrt(Ix ** 2 + Iy ** 2)
    grad_mag = (grad_mag / grad_mag.max()) * 255
    return Ix, Iy, grad_mag.astype(np.uint8)


def canny_edge_detection(img_gray, sigma=1, low_thresh=30, high_thresh=70):
    img_blur = cv2.GaussianBlur(img_gray, (5, 5), sigmaX=sigma)
    Ix, Iy, grad_mag = sobel_filter(img_blur)
    grad_dir = np.arctan2(Iy, Ix) * 180 / np.pi
    grad_dir[grad_dir < 0] += 180
    h, w = grad_mag.shape
    nms_img = np.zeros_like(grad_mag)
    for i in range(1, h - 1):
        for j in range(1, w - 1):
            angle = grad_dir[i, j]
            if (0 <= angle < 22.5) or (157.5 <= angle <= 180):
                neighbor1, neighbor2 = grad_mag[i, j + 1], grad_mag[i, j - 1]  # 水平
            elif 22.5 <= angle < 67.5:
                neighbor1, neighbor2 = grad_mag[i + 1, j + 1], grad_mag[i - 1, j - 1]  # 45°
            elif 67.5 <= angle < 112.5:
                neighbor1, neighbor2 = grad_mag[i + 1, j], grad_mag[i - 1, j]  # 垂直
            else:
                neighbor1, neighbor2 = grad_mag[i + 1, j - 1], grad_mag[i - 1, j + 1]  # 135°
            if grad_mag[i, j] >= neighbor1 and grad_mag[i, j] >= neighbor2:
                nms_img[i, j] = grad_mag[i, j]

    strong_edges = (nms_img >= high_thresh)
    weak_edges = (nms_img >= low_thresh) & (nms_img < high_thresh)
    canny_img = np.zeros_like(nms_img)
    canny_img[strong_edges] = 255
    for i in range(1, h - 1):
        for j in range(1, w - 1):
            if weak_edges[i, j] and np.any(strong_edges[i - 1:i + 2, j - 1:j + 2]):
                canny_img[i, j] = 255

    return img_blur, grad_mag, nms_img, canny_img

def harris_corner_detection(img_gray, sigma1=1, sigma2=2, alpha=0.04, thresh=0.5, window_size=3):
    img_blur = cv2.GaussianBlur(img_gray, (window_size, window_size), sigmaX=sigma1)

    Ix, Iy, _ = sobel_filter(img_blur)

    Ix2, Iy2, IxIy = Ix ** 2, Iy ** 2, Ix * Iy

    Ix2_blur = cv2.GaussianBlur(Ix2, (window_size, window_size), sigmaX=sigma2)
    Iy2_blur = cv2.GaussianBlur(Iy2, (window_size, window_size), sigmaX=sigma2)
    IxIy_blur = cv2.GaussianBlur(IxIy, (window_size, window_size), sigmaX=sigma2)

    h, w = img_gray.shape
    R = np.zeros((h, w))
    for i in range(h):
        for j in range(w):
            A, B, C = Ix2_blur[i, j], IxIy_blur[i, j], Iy2_blur[i, j]
            det_M = A * C - B ** 2
            trace_M = A + C  # 迹
            R[i, j] = det_M - alpha * (trace_M ** 2)

    R_norm = (R - R.min()) / (R.max() - R.min())
    candidates = (R_norm > thresh)
    harris_img = cv2.cvtColor(img_gray, cv2.COLOR_GRAY2BGR)
    for i in range(1, h - 1):
        for j in range(1, w - 1):
            if candidates[i, j] and (R[i, j] == np.max(R[i - 1:i + 2, j - 1:j + 2])):
                cv2.circle(harris_img, (j, i), 2, (0, 0, 255), -1)  # 红色标记角点

    return harris_img


def histogram_equalization(img_gray):
    hist, _ = np.histogram(img_gray.flatten(), 256, [0, 256])
    cdf = hist.cumsum()
    cdf_norm = (cdf - cdf.min()) * 255 / (cdf.max() - cdf.min())
    cdf_norm = cdf_norm.astype(np.uint8)
    eq_img = cdf_norm[img_gray]
    return eq_img, hist, cdf_norm

def main():
    img = cv2.imread("test_img.jpg")
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, _, sobel_res = sobel_filter(img_gray)
    plt.figure(figsize=(10, 5))
    plt.subplot(121), plt.imshow(img_gray, cmap="gray"), plt.title("Original Gray")
    plt.subplot(122), plt.imshow(sobel_res, cmap="gray"), plt.title("Sobel Gradient")
    plt.savefig("sobel_result.png"), plt.close()
    blur, grad, nms, canny_res = canny_edge_detection(img_gray)
    plt.figure(figsize=(12, 8))
    plt.subplot(221), plt.imshow(img_gray, cmap="gray"), plt.title("Original")
    plt.subplot(222), plt.imshow(blur, cmap="gray"), plt.title("Gaussian Blur")
    plt.subplot(223), plt.imshow(grad, cmap="gray"), plt.title("Gradient Magnitude")
    plt.subplot(224), plt.imshow(nms, cmap="gray"), plt.title("NMS Result")
    plt.savefig("canny_steps.png"), plt.close()
    plt.figure(figsize=(8, 4))
    plt.subplot(121), plt.imshow(canny_res, cmap="gray"), plt.title("Canny Result")
    plt.subplot(122), plt.imshow(cv2.Canny(img_gray, 30, 70), cmap="gray"), plt.title("OpenCV Canny (Compare)")
    plt.savefig("canny_result.png"), plt.close()
    window_sizes = [3, 5, 7]
    plt.figure(figsize=(15, 5))
    for idx, ws in enumerate(window_sizes):
        harris_res = harris_corner_detection(img_gray, window_size=ws)
        plt.subplot(1, 3, idx + 1), plt.imshow(cv2.cvtColor(harris_res, cv2.COLOR_BGR2RGB))
        plt.title(f"Harris (Window Size {ws})")
    plt.savefig("harris_window_test.png"), plt.close()
    eq_res, hist, cdf = histogram_equalization(img_gray)
    plt.figure(figsize=(12, 8))
    plt.subplot(221), plt.imshow(img_gray, cmap="gray"), plt.title("Original")
    plt.subplot(222), plt.imshow(eq_res, cmap="gray"), plt.title("Equalized Image")
    plt.subplot(223), plt.plot(hist), plt.title("Original Histogram")
    plt.subplot(224), plt.plot(cdf), plt.title("CDF Mapping")
    plt.savefig("hist_eq_result.png"), plt.close()


if __name__ == "__main__":
    main()