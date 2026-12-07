import pyperclip


def copy_to_clipboard(text):

    if not text:
        return False

    pyperclip.copy(text)

    return True