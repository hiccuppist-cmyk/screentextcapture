import keyboard
import time

import tkinter as tk
from winotify import Notification

from src.selection_window import SelectionWindow
from src.selection_window import SelectionWindow_quadrilateral
from src.screen_capture import capture_region
from src.screen_capture import capture_region_quadrilateral
from src.clipboard_manager import copy_to_clipboard
from src.ocr_engine import extract_text, load_openrouter_config


# OpenRouter configuration is loaded once when main.py starts.
# Keep the API key in the project's .env file; do not hard-code it here.
api_key, model = load_openrouter_config()


def capture_text():

    print("Select an area by drawing around it with the mouse...")
    print("Press ESC or right-click to cancel.")
    
    selector = SelectionWindow()
    selection = selector.select()

    if not selection:
        print("Selection cancelled. Nothing was copied.")
        return

    image = capture_region(selection)
    if image is None:
        print("No area selected.")
        return

    start = time.time()        

    print("Extracting answer with OpenRouter...")
    try:
        text = extract_text(image, api_key=api_key, model=model)
    except RuntimeError as error:
        print(f"OCR failed: {error}")
        return

    end = time.time()

    execution_time = end - start
    print(f"Execution time: {execution_time:.2f} seconds")


    if text:
        if copy_to_clipboard(text):
            print("Text copied successfully!")
     
        # print(text)
    else:
        print("No text detected.")

    root = tk.Tk()
    root.withdraw()

    notification = Notification(
    app_id="Screen Text Capture",
    title="OCR Completed",
    msg="Text successfully copied to clipboard!",
    duration="short"
    )
    notification.show()

    root.destroy()


# Antony +
def capture_text_quadrilateral():
    print("Press ESC or right-click to cancel.")
    print("Select an area of your screen...")

    selector = SelectionWindow_quadrilateral()
    region = selector.select()

    if not region:
        return

    image = capture_region_quadrilateral(region)

    if (image is None):
        print("No area selected.")
        return

    start = time.time()

    print("Extracting answer with OpenRouter...")
    try:
        text = extract_text(image, api_key=api_key, model=model)
    except RuntimeError as error:
        print(f"OCR failed: {error}")
        return

    end = time.time()

    execution_time = end - start
    print(f"Execution time: {execution_time:.2f} seconds")

    if text:
        copy_to_clipboard(text)

        print("Text copied successfully!")
        # print(text)

    else:
        print("No text detected.")

    root = tk.Tk()
    root.withdraw()

    notification = Notification(
    app_id="Screen Text Capture",
    title="OCR Completed",
    msg="Text successfully copied to clipboard!",
    duration="short"
    )
    notification.show()

    root.destroy()

#########        

def main():
    print("ScreenTextCapture is running.")
    print("Press CTRL + SHIFT + ` to capture text.")
    print("Press CTRL + ` to capture text quadrilateral.")
    print("During selection: draw with left mouse button; ESC/right-click cancels.")

    keyboard.add_hotkey("ctrl+shift+`", capture_text)
    keyboard.add_hotkey("ctrl+`", capture_text_quadrilateral)
    keyboard.wait()


if __name__ == "__main__":
    main()
