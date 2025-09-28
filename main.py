import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# Webcam & hand detector
cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1, detectionCon=0.8)

# Action text
current_action = ""

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        fingers = detector.fingersUp(hand)
        count = fingers.count(1)

        if count == 5:
            current_action = "GAS"
            pyautogui.keyDown("right")
            pyautogui.keyUp("left")

        elif count == 0:
            current_action = "BRAKE"
            pyautogui.keyDown("left")
            pyautogui.keyUp("right")

        else:
            current_action = "IDLE"
            pyautogui.keyUp("right")
            pyautogui.keyUp("left")
    else:
        current_action = "NO HAND"
        pyautogui.keyUp("right")
        pyautogui.keyUp("left")

    # Draw the current action on screen
    if current_action == "GAS":
        color = (0, 255, 0)
    elif current_action == "BRAKE":
        color = (0, 0, 255)
    elif current_action == "IDLE":
        color = (150, 150, 150)
    else:
        color = (100, 100, 100)

    cv2.putText(img, f"Action: {current_action}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, color, 3)

    # Show webcam feed
    cv2.imshow("Hill Climb Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
pyautogui.keyUp("right")
pyautogui.keyUp("left")
