import wcm
import pyautogui
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
import screen_brightness_control as sbc
cursor=.5
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
volume_controller = cast(interface, POINTER(IAudioEndpointVolume))
def volume_change(points):
    global cursor
    if points<0.8 and points>0.2:
        cursor=round(points,2)
        new_volume=round((cursor-.2)*1.66,2)
        volume_controller.SetMasterVolumeLevelScalar(new_volume, None)
        return [int(new_volume*100),cursor]
    return [int(volume_controller.GetMasterVolumeLevelScalar()*100),cursor]

def brightness_change(points):
    global cursor
    if points<0.8 and points>0.2:
        cursor=round(points,2)
        new_brightness=int(round((cursor-.2)*1.66,2)*100)
        sbc.set_brightness(new_brightness)
        return [new_brightness,cursor]
    return [sbc.get_brightness(),cursor]


def classify_gesture(prediction,points,mode):

    if prediction == "ok":
        if points[12]<0.3:
            wcm.window_to_left()
        elif points[12]>0.7:
            wcm.window_to_right()
        else:
            if points[13] <0.3:
                wcm.window_to_up()
            elif points[13]>0.7:
                wcm.window_to_down()
            else:
                wcm.switch_app()
                mode="mouse"
        return mode

    elif mode=="media":
        if prediction=="one": #play
            pyautogui.press("playpause")
        elif prediction=="two": # next
            pyautogui.press("nexttrack")
        elif prediction=="three": #previous
            pyautogui.press("prevtrack")
        elif prediction=="open_palm":
            mode="menu"
        pyautogui.sleep(.2)
        return mode


    elif mode=="present":
        if prediction=="one": #next
            pyautogui.press("right")
            pyautogui.sleep(2)
        elif prediction=="two": # previous
            pyautogui.press("left")
            pyautogui.sleep(2)
        elif prediction=="open_palm":
            mode="menu"
            pyautogui.sleep(2)
        return mode

    elif mode=="menu":
        if prediction=="one":
            mode="media"
            pyautogui.sleep(.3)
        elif prediction=="two":
            mode="present"
            pyautogui.sleep(.3)
        elif prediction=="three":
            mode="mouse"
            pyautogui.sleep(.3)
        
        return mode

    elif mode=="mouse":
        x1,y1,y2,y3=int(points[12]*1920),int(points[13]*1080),int(points[25]*1080),int(points[37]*1080)
        pyautogui.moveTo(x1,y1)
        if abs(y2-y1)<20:
            pyautogui.click()
        elif abs(y3-y1)<20:
            pyautogui.doubleClick()
        if prediction=="volume":
            pyautogui.vscroll(-50)
        elif prediction =="brightness":
            pyautogui.vscroll(50)
        elif prediction=="open_palm":
            mode="menu"
        return mode


    # if prediction == "volume":
    #     value=volume_change(points[36])
    #     return value
    # elif prediction == "brightness":
    #     value=brightness_change(points[36])
    #     return value


# def window_control(points):
#     if points[12]<0.3:
#         wcm.window_to_left()
#     elif points[12]>0.7:
#         wcm.window_to_right()
#     else:
#         if points[13] <0.3:
#             wcm.window_to_up()
#         elif points[13]>0.7:
#             wcm.window_to_down()
#         else:
#             wcm.switch_app()

