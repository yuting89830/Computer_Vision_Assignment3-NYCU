import cv2
import numpy as np
import os

# Load image
img = cv2.imread('./data_E/S__19898378.jpg')  # Change filename here for the second image
if img is None:
    raise FileNotFoundError("Image not found. Please check the path.")

# Initialize list to store clicked points
clicked_points = []
max_points = 36  # 9 x 4 chessboard corners

def click_event(event, x, y, flags, param):
    global clicked_points

    if event == cv2.EVENT_LBUTTONDOWN:
        if len(clicked_points) < max_points:
            print(f"Clicked point: ({x}, {y})")
            clicked_points.append((x, y))
            cv2.circle(img, (x, y), 5, (0, 0, 255), -1)
            cv2.imshow('image', img)

        if len(clicked_points) >= max_points:
            print(f"Total {max_points} points collected. Saving and exiting...")
            clicked_points_np = np.array(clicked_points)
            os.makedirs('./data_E', exist_ok=True)
            np.save('./data_E/S__19898378.npy', clicked_points_np)  # Change filename accordingly for second image
            cv2.destroyAllWindows()

# Set up window
cv2.imshow('image', img)
cv2.setMouseCallback('image', click_event)

print(f"Please click {max_points} chessboard corners in order (left-to-right, top-to-bottom).")
cv2.waitKey(0)
cv2.destroyAllWindows()
