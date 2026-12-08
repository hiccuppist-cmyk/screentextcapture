# ScreenTextCapture

A Windows screen-text capture utility. Select a region of the screen, send its
image to an OpenRouter vision model for text extraction, and copy the result
to the clipboard.

## Selection shortcuts

- `Ctrl + Shift + ``: freehand selection. Hold the left mouse button and draw
  around the text, then release to scan.
- `Ctrl + ``: rectangular selection.
- During freehand selection, press `Esc` or right-click to cancel. A cancelled
  selection does not run OCR or change the clipboard.

The freehand capture masks pixels outside the polygon before sending the image
for text extraction.

## Requirements

- Windows 10/11
- Python 3.10 or newer
- An OpenRouter account and API key
- Internet access while extracting text

Tesseract is no longer required. This project uses OpenRouter for OCR and
Python's standard-library HTTP client; it does not use `pytesseract`,
Tesseract, EasyOCR, or PaddleOCR.

## Install

Open PowerShell in the `screentextcapture` project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, run the install command
without activating it:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Configure OpenRouter

1. Create a new API key at https://openrouter.ai/keys.
2. Copy `.env.example` to a new file named `.env` in the same folder as
   `main.py`.
3. Open `.env` and replace the placeholder with your new key:

```dotenv
OPENROUTER_API_KEY=your_new_key_here
OPENROUTER_MODEL=google/gemini-2.5-flash
```

Keep the key private. Do not paste it into source code, screenshots, GitHub,
or chat. The `.env` file is excluded by `.gitignore`.

The default model is configurable. If OpenRouter reports that the model is
unavailable or does not support image input, choose a currently available
vision model from https://openrouter.ai/collections/vision-models and update
`OPENROUTER_MODEL` in `.env`. The model's OpenRouter catalog entry must list
`image` as an input modality. Model availability and pricing can change.

## Run

```powershell
python main.py
```

The program prints the two shortcuts in the terminal. Select the screen region
and wait for the model response. Extracted text is copied to the clipboard.

## Troubleshooting

- **Missing API key:** confirm `.env` is beside `main.py`, and that the
  variable is named `OPENROUTER_API_KEY`.
- **401/403:** check the key and your OpenRouter account permissions/credits.
- **404 or no provider/model:** update `OPENROUTER_MODEL` to a currently
  available model that accepts image input.
- **Network/timeout:** check your internet connection and try again.
- **No text returned:** select a sharper/larger region with readable contrast.

## Notes

- The selected screenshot is sent to OpenRouter for processing. Do not select
  confidential information unless you are comfortable sending it to the
  selected model provider through OpenRouter.
- The `keyboard` package may require permission to register global shortcuts
  on some Windows configurations.
- The included `main.spec` is the existing PyInstaller spec. Build an EXE only
  after configuring and testing the Python application.
