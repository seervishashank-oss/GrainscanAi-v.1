def climate_assessment(temperature, humidity, grain="Unknown"):
    result = {
        "grain": grain,
        "temperature_c": temperature,
        "relative_humidity_percent": humidity,
        "assessment": [],
        "note": "These are user-entered ambient conditions, not direct measurements of grain moisture or grain temperature."
    }
    if temperature is None and humidity is None:
        result["assessment"].append("No environmental readings supplied.")
        return result
    if temperature is not None:
        if temperature >= 30:
            result["assessment"].append("Warm ambient conditions may accelerate deterioration; monitor grain and storage closely.")
        elif temperature <= 15:
            result["assessment"].append("Cool ambient conditions generally slow many storage deterioration processes.")
        else:
            result["assessment"].append("Moderate ambient temperature; continue routine monitoring.")
    if humidity is not None:
        if humidity >= 65:
            result["assessment"].append("High ambient relative humidity increases moisture-ingress risk.")
        elif humidity <= 40:
            result["assessment"].append("Low ambient relative humidity; maintain sealed storage to avoid moisture fluctuations.")
        else:
            result["assessment"].append("Moderate ambient relative humidity; continue monitoring.")
    return result
