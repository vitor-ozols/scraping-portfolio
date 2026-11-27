import cv2, csv
import numpy as np

output = 'C:\\Users\\example-user\\Desktop\\Somov\\Imagens_3_Bolinha\\'

with open('data.txt', 'r', encoding='utf-8', errors='ignore') as lb:
    reader = csv.reader(lb, delimiter="\t")

    for r in reader:

        # Load image
        img = cv2.imread(r[0])

        # Initialize blank mask image of same dimensions for drawing the shapes
        shapes = np.zeros_like(img, np.uint8)

        # Draw shapes
        #cv2.rectangle(shapes, (5, 5), (100, 75), (255, 255, 255), cv2.FILLED)
        cv2.circle(shapes, (int(r[4]), int(r[3])), int(r[5])*2, (128,0,0), cv2.FILLED)

        # Generate output by blending image with shapes image, using the shapes
        # images also as mask to limit the blending to those parts
        out = img.copy()
        alpha = 0.8
        mask = shapes.astype(bool)
        out[mask] = cv2.addWeighted(img, -1, shapes, 1 - alpha, 1)[mask]

        sm_img = cv2.resize(img, (0, 0), fx=0.3, fy=0.3)
        sm_shpae = cv2.resize(shapes, (0, 0), fx=0.3, fy=0.3)
        sm_out = cv2.resize(out, (0, 0), fx=0.3, fy=0.3)
        #cv2.imshow('Image', sm_img)
        #cv2.imshow('Shapes', sm_shpae)
        #cv2.imshow('Output', sm_out)
        cv2.imwrite(output + r[1] + "-" + r[2] + '.png', out)
        print(r)


        # Visualization
        #cv2.imshow('Image', img)
        #cv2.imshow('Shapes', shapes)
        #cv2.imshow('Output', out)
        #cv2.waitKey(0)
        #cv2.destroyAllWindows()
