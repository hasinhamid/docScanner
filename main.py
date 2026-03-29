import cv2 as cv
from code.core import pro
import os



if __name__ == "__main__":

    input_folder = "input"
    output_folder = "Savedoutput"
    valid_ext = (".jpg", ".jpeg", ".png")

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(valid_ext):

            path = os.path.join(input_folder, filename)
            img = cv.imread(path)

            if img is None:
                print(f"Skipping {filename} (cannot read)")
                continue
            
            if img.shape[0]>1200 or img.shape[1]>1200:
                img= cv.resize(img, None, fx=0.5, fy=0.5, interpolation=cv.INTER_AREA)
            img =pro(img)
        
            # save output
            #save_path = os.path.join(output_folder, "scaned_" + filename)
            #cv.imwrite(save_path, img)

