import cv2
import numpy as np
from pathlib import Path

def analyze_image(image_path: Path, grain: str):
    """Baseline computer-vision screening. Not a trained grain classifier."""
    image = cv2.imread(str(image_path))
    if image is None:
        raise ValueError("Could not read uploaded image.")
    h, w = image.shape[:2]
    scale = min(1.0, 1400 / max(h, w))
    if scale < 1:
        image = cv2.resize(image, (int(w*scale), int(h*scale)))
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Conservative image-level indicators; not per-grain labels.
    brightness = float(np.mean(gray))
    saturation = float(np.mean(hsv[:,:,1]))
    dark_fraction = float(np.mean(gray < 65))
    pale_fraction = float(np.mean((gray > 205) & (hsv[:,:,1] < 65)))
    contrast = float(np.std(gray))
    blur = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    quality = 100 - (dark_fraction * 38) - (pale_fraction * 15)
    quality = round(max(0, min(100, quality)), 1)

    flags = []
    if dark_fraction > 0.12: flags.append("High proportion of dark pixels; inspect for dark spots or shadows.")
    if pale_fraction > 0.20: flags.append("Pale/chalky-looking regions may be present; confirm visually.")
    if blur < 35: flags.append("Image may be blurred; retake in focus.")
    if brightness < 45: flags.append("Image is too dark for dependable visual screening.")
    if not flags: flags.append("No strong image-level warning detected; this does not certify grain safety.")

    # A heuristic estimate only; never represent as measured grain moisture.
    moisture_proxy = round(max(0.0, min(100.0, (saturation * 0.025) + (brightness * 0.035))), 1)

    return {
        "grain": grain,
        "method": "OpenCV visual screening heuristic (not a trained AI model)",
        "image_dimensions": {"width": int(image.shape[1]), "height": int(image.shape[0])},
        "visual_quality": quality,
        "moisture": {
            "value": None,
            "status": "Not measurable from ordinary RGB image",
            "visual_proxy": moisture_proxy,
            "note": "Visual proxy is not moisture content. Use a calibrated grain moisture meter for a real percentage."
        },
        "indicators": {
            "dark_pixel_fraction_percent": round(dark_fraction*100, 1),
            "pale_pixel_fraction_percent": round(pale_fraction*100, 1),
            "brightness": round(brightness, 1),
            "contrast": round(contrast, 1),
            "sharpness_score": round(blur, 1)
        },
        "warnings": flags,
        "defect_classes": [
            {"name": "Dark / damaged appearance", "status": "possible" if dark_fraction > .12 else "not strongly indicated"},
            {"name": "Chalky / pale appearance", "status": "possible" if pale_fraction > .20 else "not strongly indicated"},
            {"name": "Broken grains", "status": "requires trained object-detection model"},
            {"name": "Insect / fungal / bacterial damage", "status": "cannot be confirmed from this baseline"}
        ],
        "confidence_note": "No validated ML model is installed. Results are preliminary image-level indicators, not a grading certificate."
    }
