import cv2 as cv
import numpy as np

def getScanned(imgpath):
    img= cv.imread(imgpath)
    
    if img is None:
        raise ValueError(f"Unable to read image from {imgpath}")
    cv.imshow("Original",img)
    cv.waitKey(0)
    imgGray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    cv.imshow("Gray",imgGray)
    cv.waitKey(0)
    imgBlur= cv.GaussianBlur(imgGray,(5,5),0)
    cv.imshow("Blur",imgBlur)
    cv.waitKey(0)
    edge= cv.Canny(imgBlur,75,200)

    cv.imshow("Canny",edge)
    cv.waitKey(0)


if __name__ == "__main__":
    getScanned("/mnt/cs/codes/Projects/docScanner/input/Screenshot_20260327_151450.png")
    cv.waitKey(0)
    cv.destroyAllWindows()