
import cv2 as cv
from .imgpro import getScanned
from .prospectiveCng import four_point_transform

def pro(img) :
    if img is None:
        raise ValueError("Unable to read image from webcam")
    
    #if u want to see the process uncmnt the below lines
    #cv.imshow("Original",img)
    #cv.waitKey(0)                                                                       
    docedge= getScanned(img)
    if docedge is None:
        raise ValueError("Document edges not found.")
    warped= four_point_transform(img,docedge.reshape(4,2))
    if warped.shape[0]<300 or warped.shape[1]<300:
        warped = cv.resize(warped, None, fx=2, fy=2, interpolation=cv.INTER_CUBIC)
    #if u want to see the process uncmnt the below lines
    #cv.imshow("Warped",warped)
    #cv.waitKey(0)
    #cv.destroyAllWindows()

    return warped