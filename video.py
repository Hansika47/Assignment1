import cv2

cap = cv2.VideoCapture("input.mp4")

if not cap.isOpened():
    print("Error: input.mp4 not found")
    exit()

w, h = 320, 240

# Simple video writer (fixed fps = 20)
out = cv2.VideoWriter("resized_video.avi",
                      cv2.VideoWriter_fourcc(*'XVID'),
                      20, (w, h))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    r = cv2.resize(frame, (w, h))
    cv2.imshow("Video", r)
    out.write(r)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()