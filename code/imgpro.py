import cv2 as cv
import numpy as np

def getScanned(img):
    if img is None:     # checks if image exists or not
        raise ValueError("Unable to read image.")
    
    imgGray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)   # converts the image to gray scale
    
    imgBlur= cv.GaussianBlur(imgGray,(5,5),0)      # applies Gaussian blur to the image to reduce noise
    
    edge= cv.Canny(imgBlur,50,200)          # applies Canny edge detection to find edges

    kernel = np.ones((3,3), np.uint8)
    edge = cv.morphologyEx(edge, cv.MORPH_CLOSE, kernel) #to fill gaps that distrups contour finding
    cv.imshow("Edge",edge)
    cv.waitKey(0)
    cntr,_ = cv.findContours(edge,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
    cntr= sorted(cntr,key=cv.contourArea,reverse=True)
    docedge= None
    for cnt in cntr:
        perimater= cv.arcLength(cnt,True)
        approx= cv.approxPolyDP(cnt,0.1*perimater,True)
        if len(approx)==4:
            docedge= approx
            cv.imshow("Contour",cv.polylines(img.copy(),[docedge],True,(0,255,0),3))
            cv.waitKey(0)
            break
    return docedge
    

if __name__ == "__main__":
    getScanned("/mnt/cs/codes/Projects/docScanner/input/Untitled.jpeg")
    cv.waitKey(0)
    cv.destroyAllWindows()