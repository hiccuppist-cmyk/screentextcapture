# OCR Screen Capture

A Windows Python utility that lets you start a screen OCR capture with `Ctrl + Shift + X` or `Ctrl + Shift + Z`, draw a freehand outline around text, and copy recognized text to the clipboard.

## Updated selection controls

- Hold the **left mouse button** and draw a freehand outline around the text.
- Release the mouse button to capture and run OCR.
- Press **Esc** to cancel the selection.
- Or **right-click** to cancel the selection.
- A cancelled selection does not run OCR and does not change the clipboard.

The capture is cropped to the polygon's bounding area, and pixels outside the drawn polygon are made white before OCR.

## Requirements

- Windows 10/11
- Python 3.10 or newer
- Tesseract OCR installed separately

## Install

Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, you can install without activating the environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Install Tesseract OCR for Windows from the UB Mannheim build page:
https://github.com/UB-Mannheim/tesseract/wiki

The OCR engine currently uses this default executable path:
`C:\Program Files\Tesseract-OCR\tesseract.exe`

If Tesseract is installed elsewhere, update `pytesseract.pytesseract.tesseract_cmd` in `src/ocr_engine.py`.

## Run

```powershell
python main.py
```

Then press `Ctrl + Shift + X` or `Ctrl + Shift + Z` to start selecting text.

## Notes

- The current screen-capture implementation uses the monitor coordinates returned by the selection window. Test on the primary display first.
- OCR quality depends on the clarity, size, language, and contrast of the selected text.
- The `keyboard` package may require permission to register a global keyboard shortcut on some Windows configurations.
