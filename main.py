import os
os.environ['TF_ENABLE_ONEDNN_OPTS']='0'
import cv2
import mediapipe as mp
import pickle
import numpy as np
import threading
import wcm
import pyautogui
from gui import *

# Load trained model
with open("gesture_model.pkl", "rb") as f:
    model = pickle.load(f)
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mode="menu"
cap = cv2.VideoCapture(0)
prediction=""
cursor=.4
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_frame)
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            # Extract landmarks
            landmarks = []
            for lm in hand_landmarks.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])
            points=landmarks
            # Predict gesture
            landmarks = np.array(landmarks).reshape(1, -1)
            prediction = model.predict(landmarks)[0]
            mode=classify_gesture(prediction,points,mode)
            # Display predicted gesture
        if mode!="mouse":
            cv2.putText(frame, prediction, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            if prediction =="volume" :
                value=volume_change(points[36])
                cv2.rectangle(frame,(128,300),(520,350),(0,255,0), 10)
                cv2.rectangle(frame,(142,325),(max(142,round(value[1]*640)),325),(255,0,255), 40)
                cv2.putText(frame, f"{value[0]} %", (250,250), cv2.FONT_HERSHEY_SIMPLEX, 1, ( 0,255,0), 3)
            elif prediction =="brightness":
                value=brightness_change(points[36])
                cv2.rectangle(frame,(128,300),(520,350),(0,255,0), 10)
                cv2.rectangle(frame,(142,325),(max(142,round(value[1]*640)),325),(255,0,255), 40)
                cv2.putText(frame, f"{value[0]} %", (250,250), cv2.FONT_HERSHEY_SIMPLEX, 1, ( 0,255,0), 3)


    
    
    cv2.putText(frame, "Mode : "+mode, (300, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 200), 2)

    
    # else:
    #     # cv2.rectangle(frame, (0,0), (192,144),(0, 255, 0), 5)  
    #     # cv2.rectangle(frame, (448,0), (640,144),( 255,0, 0), 5)
    #     # cv2.rectangle(frame, (0,336), (192,480),(255, 255, 0), 5)
    #     # cv2.rectangle(frame, (448,336), (640,480),(0, 255, 255), 5)
    #     # cv2.rectangle(frame, (192,144), (448,336),(255, 0, 255), 5)
    #     cv2.line(frame, (192,0), (192,480),(255, 0, 255), 5)
    #     cv2.line(frame, (448,0), (448,480),(255, 0, 255), 5)
    #     cv2.line(frame, (0,144), (640,144),(255, 0, 255), 5)
    #     cv2.line(frame, (0,336), (640,336),(255, 0, 255), 5)

    cv2.imshow("Hand Gesture Recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()