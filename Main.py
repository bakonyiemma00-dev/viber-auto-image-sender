import os
import time
import io
import pyautogui
import pyperclip
import win32clipboard
from PIL import Image
import ctypes
import pygetwindow as pw


FOLDER=r"Folder/Path/" #replace it with your own folder path
NAME= "xy"  #add your own variable
print(os.listdir(FOLDER))
old_files=set(os.listdir(FOLDER))


msgbox = ctypes.windll.user32.MessageBoxW
msgbox.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint]
msgbox.restype = ctypes.c_int



def copy_image_to_clipboard(path):
    picture = Image.open(path)
    output = io.BytesIO()
    picture.convert("RGB").save(output, "BMP")
    randomfuck = output.getvalue()[14:]
    output.close()

    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, randomfuck)
    win32clipboard.CloseClipboard()



while True:
    time.sleep(3)
    current_files = set(os.listdir(FOLDER))
    new_files= current_files - old_files
    old_files = current_files
    if new_files:


      for file in new_files:
          if file.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".jfif")):

              answer = msgbox(None, f"Should I send it?:\n{file}", "Send", 0x41024) == 6

              if answer:
                full_path = os.path.join(FOLDER, file)

                windows = pw.getWindowsWithTitle("Viber")
                viber = windows[0]
                if viber.isMinimized:
                    viber.restore()
                viber.activate()
                time.sleep(1.5)



                pyautogui.hotkey("ctrl", "f")
                time.sleep(1.0)
                pyautogui.hotkey("ctrl", "a")
                pyautogui.press("backspace")
                time.sleep(0.3)


                pyperclip.copy(NAME)
                pyautogui.hotkey("ctrl", "v")
                time.sleep(1.0)

                pyautogui.click(223, 392)
                time.sleep(0.8)
                pyautogui.click(viber.left + (viber.width // 2), viber.bottom - 45)
                time.sleep(0.5)





                copy_image_to_clipboard(full_path)
                time.sleep(0.8)
                pyautogui.hotkey("ctrl", "v")
                time.sleep(1.5)

                pyautogui.hotkey("ctrl", "a")
                pyautogui.press("backspace")
                time.sleep(0.3)


                pyautogui.press("enter")





                print("clever guy!")





















