from backend.analyzer import analyze_image

def analyze_lot(paths, grain):
    names = ["Top", "Middle", "Bottom"]
    portions = []
    for name, path in zip(names, paths):
        r = analyze_image(path, grain)
        portions.append({
            "portion": name,
            "visual_quality": r["visual_quality"],
            "warnings": r["warnings"],
            "indicators": r["indicators"]
        })
    scores = [p["visual_quality"] for p in portions]
    avg = round(sum(scores)/len(scores), 1)
    spread = round(max(scores)-min(scores), 1)
    return {
        "grain": grain,
        "portions": portions,
        "overall_visual_quality": avg,
        "variation_points": spread,
        "interpretation": "Large variation between portions suggests non-uniform visible condition; inspect and sample the lot further.",
        "shelf_life": {
            "status": "Not predicted",
            "note": "A defensible shelf-life prediction needs measured moisture, storage temperature/RH, packaging, pest status and validated grain-specific data."
        }
    }
