# Detect the paper hand gesture with the webcam, comparing the hand contour with the picture paper_1.png
# Run it directly, Enter closes the window. paper_1.png is not in the repo
# Does not parse as it is: the block after drawContours has one tab too many
import numpy as np
import cv2

# Return True if the contour c does not have 4 corners once simplified
def is_contour_bad(c):
	# approximate the contour
	peri = cv2.arcLength(c, True)
	# 3% of the perimeter is the precision of the approximation
	approx = cv2.approxPolyDP(c, 0.03 * peri, True) 
	# the contour is 'bad' if it is not a rectangle
	return not len(approx) == 4

# Initlaize background subtractor
# Only used in the commented line in the loop. This name does not exist anymore in OpenCV 3 and later
foreground_background = cv2.BackgroundSubtractorMOG()

# Not called in this file
def get_contour_areas(contours):
    # returns the areas of all contours as list
    all_areas = []
    for cnt in contours:
        area = cv2.contourArea(cnt)
        all_areas.append(area)
    return all_areas

# 0 is the first webcam
cap = cv2.VideoCapture(0)
# HSV limits (hue, saturation, value). Hue 0 to 20 is the red/orange/skin range, not purple
lower_purple = np.array([0,48,80])
upper_purple = np.array([20,255,255])
# The picture of the paper hand, resized to the size used for the webcam frames
image = cv2.imread('paper_1.png')
template = cv2.resize(image, (640, 480), interpolation = cv2.INTER_AREA)
image = template
template  = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
#blurred = cv2.GaussianBlur(template, (7, 7), 0)
# 1 is THRESH_BINARY_INV, dark pixels become white
ret, thresh1 = cv2.threshold(template, 127, 255, 1)
# Extract Contours
contours, hierarchy = cv2.findContours(thresh1.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
# Keep the biggest contour as the template of the hand
sorted_contours = sorted(contours, key=cv2.contourArea, reverse=True)
template_contour = sorted_contours[0]      #to select the second largest image after the background
# hull and template_size are not used after
hull = cv2.convexHull(template_contour)
template_size = len(hull)

# One turn per webcam frame
while True:
	ret, frame = cap.read()
	# Smoothing the frame but keeping the edges
	frame = cv2.bilateralFilter(frame, 9, 75, 75)
	 # Convert imagclee from RBG/BGR to HSV so we easily filter
	hsv_img = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    	# Use inRange to capture only the values between lower & upper_blue
	mask = cv2.inRange(hsv_img, lower_purple, upper_purple)
    	# Perform Bitwise AND on mask and our original frame
	frame = cv2.bitwise_and(frame, frame, mask=mask)
	frame = cv2.resize(frame, (640, 480), interpolation = cv2.INTER_AREA)
	gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
	#gray = foreground_background.apply(gray)
	#gray = cv2.Canny(gray, 30, 200)
	# Keep pixels brighter than 127 in white
	ret, thresh = cv2.threshold(gray, 127, 255, 0)
	contours, hierarchy = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
	# Only shape_paper is drawn below, scissor and stone were never added
	shape_paper = "paper hand"
	shape_scissor = "scissor"
	shape_stone = "stone"
	cx = 0
	cy = 0
	# Compare each contour with 4 corners to the template
	for cnt in contours:
		if is_contour_bad(cnt) == False :	
			hull1 = cv2.convexHull(cnt)
			# matchShapes gives 0 for the same shape, 3 is the method CONTOURS_MATCH_I3
			match = cv2.matchShapes(template_contour, cnt, 3, 0.0)    
			# 0.15 is the limit to accept the match
			if (match < 0.15 ):
				cv2.drawContours(frame, [hull1], 0, (0, 255, 0), 3)
					# Center of the contour, to place the text
					M = cv2.moments(cnt)
					cx = int(M["m10"] / M["m00"])
					cy = int(M["m01"] / M["m00"])
					cv2.putText(frame, shape_paper, (cx-50, cy), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 1)

	cv2.imshow('matching', frame)
	if cv2.waitKey(1) == 13: #13 is the Enter Key
	 	break

cap.release()
cv2.destroyAllWindows()
