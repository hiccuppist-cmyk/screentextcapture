import keyboard

from src.selection_window import SelectionWindow
from src.selection_window import SelectionWindow_quadrilateral
from src.screen_capture import capture_region
from src.screen_capture import capture_region_quadrilateral
from src.clipboard_manager import copy_to_clipboard
from src.ocr_engine import extract_text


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

    print("Extracting text...")
    text = extract_text(image)

    if text:
        if copy_to_clipboard(text):
            print("Text copied successfully!")
        else:
            print("Could not copy text to clipboard.")
        print(text)
    else:
        print("No text detected.")


# Antony +
def capture_text_quadrilateral():
    print("Select an area of your screen...")

    selector = SelectionWindow_quadrilateral()
    region = selector.select()

    if not region:
        return

    image = capture_region_quadrilateral(region)

    print("Extracting text...")

    text = extract_text(image)

    if text:
        copy_to_clipboard(text)

        print("Text copied successfully!")
        print(text)

    else:
        print("No text detected.")

#########        

def main():
    print("ScreenTextCapture is running.")
    print("Press CTRL + SHIFT + X to capture text.")
    print("Press CTRL + SHIFT + Z to capture text quadrilateral.")
    print("During selection: draw with left mouse button; ESC/right-click cancels.")

    keyboard.add_hotkey("ctrl+shift+x", capture_text)
    keyboard.add_hotkey("ctrl+shift+z", capture_text_quadrilateral)
    keyboard.wait()


if __name__ == "__main__":
    main()
