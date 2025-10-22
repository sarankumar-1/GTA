import os
os.environ['TF_ENABLE_ONEDNN_OPTS']='0'
import cv2
import mediapipe as mp
import pandas as pd
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
cap = cv2.VideoCapture(0)
data = []
ch='y'
while ch !='n':
       # Open webcam
    
    gesture_label = input("Enter Gesture Label: ")
    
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
    
                # Extract landmark coordinates
                landmarks = []
                for lm in hand_landmarks.landmark:
                    landmarks.extend([lm.x, lm.y, lm.z])
    
                landmarks.append(gesture_label)
                data.append(landmarks)
    
        cv2.imshow("Hand Gesture Collection", frame)
    
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    ch=input("Wanna train more (y/n):  ")   
cap.release()
cv2.destroyAllWindows()
    
    # Save data to CSV
columns=[]
for i in "xyz":
    for j in range(21):
        columns.append(f'{i}{j}')
columns.append('gesture')
df = pd.DataFrame(data, columns=columns)
df.to_csv("hand_gesture_data.csv",mode='a',header=False ,index=False)
print("Data collection complete! Saved to hand_gesture_data.csv.")
    