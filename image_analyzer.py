import cv2

def analyze_image(image_path):
    img = cv2.imread(image_path)

    height, width, channels = img.shape

    return {
        "width": width,
        "height": height,
        "channels": channels
    }