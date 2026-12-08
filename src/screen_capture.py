import mss
from PIL import Image, ImageDraw


def capture_region(selection):
    """Capture a freehand selection and whiten pixels outside its polygon."""
    if not selection:
        return None

    left, top, right, bottom = selection["bbox"]
    points = selection["points"]

    monitor = {
        "left": left,
        "top": top,
        "width": right - left,
        "height": bottom - top,
    }

    with mss.mss() as screenshot:
        captured = screenshot.grab(monitor)
        image = Image.frombytes("RGB", captured.size, captured.rgb)

    # Build a mask in crop-local coordinates so OCR ignores the area outside
    # the user's freehand outline, even though the screenshot itself is a box.
    mask = Image.new("L", image.size, 0)
    local_points = [(x - left, y - top) for x, y in points]
    ImageDraw.Draw(mask).polygon(local_points, fill=255)
    white_background = Image.new("RGB", image.size, "white")
    return Image.composite(image, white_background, mask)

### Antony +
def capture_region_quadrilateral(region):

    left, top, right, bottom = region

    monitor = {
        "left": left,
        "top": top,
        "width": right - left,
        "height": bottom - top
    }

    if monitor["width"] <= 0 or monitor["height"] <= 0:
        return None

    with mss.mss() as screenshot:
        captured = screenshot.grab(monitor)

        image = Image.frombytes(
            "RGB",
            captured.size,
            captured.rgb
        )

    return image

###
