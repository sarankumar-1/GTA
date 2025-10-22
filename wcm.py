import pyautogui

def window_to_left():
    pyautogui.keyDown("win")
    pyautogui.press("left")
    pyautogui.keyUp("win")
    pyautogui.press("enter")
    pyautogui.sleep(.2)
def window_to_right():
    pyautogui.keyDown("win")
    pyautogui.press("right")

    pyautogui.keyUp("win")
    pyautogui.press("enter")
    pyautogui.sleep(.2)
def window_to_up():
    pyautogui.keyDown("win")
    pyautogui.press("up")

    pyautogui.keyUp("win")
    pyautogui.press("enter")
    pyautogui.sleep(.2)
def window_to_down():
    pyautogui.keyDown("win")
    pyautogui.press("down")
    pyautogui.keyUp("win")
    pyautogui.press("enter")
    pyautogui.sleep(.2)
def switch_app():
    pyautogui.hotkey("win","tab")
    pyautogui.sleep(2)
    
    
