import cv2, csv
import numpy as np

output = r'C:\Users\example-user\Desktop\Somov\Imagens com Bolinha' + '\\'

with open('data.txt', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        # Load image
        img = cv2.imread(r[0])
        cv2.circle(img, (int(r[4]), int(r[3])), int(r[5])*2, (0,255,255), cv2.FILLED)

        font = cv2.FONT_HERSHEY_SIMPLEX
        bottomLeftCornerOfText = (int(r[4])-int(r[5]), int(r[3])+int(r[5]))
        fontScale = int(r[5])/15
        fontColor = (0, 0, 0)
        lineType = 2

        cv2.putText(img, r[2],
                    bottomLeftCornerOfText,
                    font,
                    fontScale,
                    fontColor,
                    lineType)

        sm_img = cv2.resize(img, (0, 0), fx=0.3, fy=0.3)
        cv2.imshow('Output', sm_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
