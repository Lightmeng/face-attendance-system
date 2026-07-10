import cv2

# Open webcam (0 = default camera)
cap = cv2.VideoCapture(0)

while True:
    # Read each frame
    success, frame = cap.read()
    
    if not success:
        print("Cannot access camera")
        break
    
    # Show the frame in a window
    cv2.imshow("Camera Test", frame)
    
    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Clean up
cap.release()
cv2.destroyAllWindows()