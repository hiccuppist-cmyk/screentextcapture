import pytesseract
from pytesseract import Output

# Configure this path for Windows if necessary.
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image, confidence_threshold=90):
    data = pytesseract.image_to_data(
        image,
        output_type=Output.DICT,
        config="--oem 3 --psm 6"
    )

    lines = {}

    for i, word in enumerate(data["text"]):
        word = word.strip()

        if not word:
            continue

        confidence = float(data["conf"][i])

        if confidence >= confidence_threshold:
            key = (
                data["page_num"][i],
                data["block_num"][i],
                data["par_num"][i],
                data["line_num"][i]
            )

            lines.setdefault(key, []).append(word)

    return "\n".join(
        " ".join(words) for words in lines.values()
    )