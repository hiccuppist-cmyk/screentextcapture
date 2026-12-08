"""OCR through an OpenRouter vision model (no local OCR engine required)."""

import base64
import json
import os
import urllib.error
import urllib.request
from io import BytesIO


API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "google/gemini-2.5-flash"


def _load_dotenv():
    """Load simple KEY=VALUE entries from the project .env without dependencies."""
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    if not os.path.isfile(env_path):
        return

    try:
        with open(env_path, "r", encoding="utf-8") as env_file:
            for raw_line in env_file:
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                if key and key not in os.environ:
                    os.environ[key] = value
    except OSError:
        # Environment variables can still be used if .env cannot be read.
        pass


def load_openrouter_config():
    """Load OpenRouter settings once and return (api_key, model)."""
    _load_dotenv()
    configured_api_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
    configured_model = os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL).strip()
    return configured_api_key, configured_model


def _image_data_url(image):
    """Convert a PIL image to a compact JPEG data URL for OpenRouter."""
    buffer = BytesIO()
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    elif image.mode == "L":
        image = image.convert("RGB")
    image.save(buffer, format="JPEG", quality=92, optimize=True)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def extract_text(image, confidence_threshold=None, *, api_key=None, model=None):
    """Extract text from a PIL image using OpenRouter's chat completions API.

    `confidence_threshold` is accepted for compatibility with the previous
    Tesseract implementation, but is not used by vision-language models.
    """
    if image is None:
        return ""

    _load_dotenv()
    

    if not api_key:
        raise RuntimeError(
            "OpenRouter API key is missing. Add OPENROUTER_API_KEY to the "
            "project .env file or set it as a Windows environment variable."
        )
    if not model:
        raise RuntimeError("OPENROUTER_MODEL is empty. Set a vision-capable model ID.")

    payload = {
        "model": model,
        "temperature": 0,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "I am currently taking an assessment and I will share the screenshot of the problem."
                            "First, read the problem from the image."
                            "Second, answer for the problem."
                            "Give me both the problem and answer with following format."
                            """
                            {
                                Question: <problem statement from the image>
                                Answer: <answer for the problem>
                            }
                            """
                            "Screenshot might contain multiple questions, so give me answer for all the questions in the same format."
                        ),
                    },
                    {
                        "type": "image_url",
                        "image_url": {"url": _image_data_url(image)},
                    },
                ],
            }
        ],
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://localhost/screentextcapture",
            "X-Title": "ScreenTextCapture",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            details = exc.read().decode("utf-8", errors="replace")
            parsed = json.loads(details)
            message = parsed.get("error", {}).get("message", details)
        except (ValueError, AttributeError):
            message = "The API returned an error response."
        if exc.code in (401, 403):
            raise RuntimeError(
                "OpenRouter authentication failed. Check that your new API key "
                "is valid and has available credits/permissions."
            ) from exc
        if exc.code == 404:
            raise RuntimeError(
                f"OpenRouter could not find or route model '{model}'. Choose a "
                "currently available vision model and set OPENROUTER_MODEL. "
                f"Details: {message}"
            ) from exc
        raise RuntimeError(
            f"OpenRouter request failed (HTTP {exc.code}): {message}"
        ) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"Could not connect to OpenRouter: {exc.reason}"
        ) from exc
    except (TimeoutError, OSError) as exc:
        raise RuntimeError(f"OpenRouter request failed: {exc}") from exc
    except (json.JSONDecodeError, KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("OpenRouter returned an unexpected response.") from exc

    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("OpenRouter response did not contain extracted text.") from exc

    # Some providers return content as an array of text blocks.
    if isinstance(content, list):
        content = "\n".join(
            part.get("text", "")
            for part in content
            if isinstance(part, dict) and part.get("type") == "text"
        )

    return content.strip() if isinstance(content, str) else ""
