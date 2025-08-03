import cv2  # OpenCV import kiya

# Step 1: Haar Cascade (Face detection model) load karo
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Step 2: Webcam access karo (0 means default camera)
cap = cv2.VideoCapture(0)

# Step 3: Loop chalao jab tak 'e' dabaya nahi jaye
while True:
    # Step 4: Webcam se ek frame uthao
    ret, frame = cap.read()

    # Step 5: Frame ko grayscale mein convert karo
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Step 6: Face detect karo
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5) #scale factor means upto what this image can be resized(1.1=10%resize) miniNeighbors= how many mini reactangles required for scan

    # Step 7: Har face pe rectangle daalo
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)  # Blue rectangle

    # Step 8: Frame show karo
    cv2.imshow('DANUJ CAM', frame)

    # Step 9: Agar user 'q' dabaye to loop break karo
    if cv2.waitKey(1) & 0xFF == ord('e'): #wait 1 ms and after 1ms the app will be close only if you pressed e
        break

# Step 10: Cleanup - Camera band karo aur window close karo
cap.release()
cv2.destroyAllWindows()
