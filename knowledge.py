GRAIN_DATA = {
 "rice": {"scientific_name":"Oryza sativa","group":"Cereal","notes":"Rice is commonly stored dry and protected from moisture, insects and rodents.","storage":"Use clean, dry, sealed storage; monitor moisture, insects and temperature."},
 "wheat": {"scientific_name":"Triticum aestivum","group":"Cereal","notes":"Wheat quality depends on variety, harvest maturity, moisture and storage conditions.","storage":"Dry to locally recommended safe moisture before long-term storage; keep cool, clean and pest-controlled."},
 "maize": {"scientific_name":"Zea mays","group":"Cereal","notes":"Maize kernels are vulnerable to mould and insect damage when stored damp or warm.","storage":"Dry promptly, aerate where appropriate and inspect for mould and insects."},
 "barley": {"scientific_name":"Hordeum vulgare","group":"Cereal","notes":"Barley is used for food, feed and malting; end-use quality requirements differ.","storage":"Keep dry, cool and protected from cross-contamination."},
 "oats": {"scientific_name":"Avena sativa","group":"Cereal","notes":"Oats contain relatively high lipid levels compared with many cereal grains.","storage":"Protect from heat, moisture and rancidity; use clean airtight storage."},
 "sorghum": {"scientific_name":"Sorghum bicolor","group":"Cereal","notes":"Sorghum is drought tolerant and stored as a dry cereal grain.","storage":"Keep dry and protect against storage insects."},
 "pearl millet": {"scientific_name":"Cenchrus americanus","group":"Millet","notes":"Pearl millet is a nutritious millet; storage stability depends on moisture and handling.","storage":"Store clean and dry; protect from insects and humidity."},
 "finger millet": {"scientific_name":"Eleusine coracana","group":"Millet","notes":"Finger millet is rich in minerals and commonly consumed as whole grain or flour.","storage":"Keep dry, cool and pest-free."},
 "foxtail millet": {"scientific_name":"Setaria italica","group":"Millet","notes":"Foxtail millet is a small-seeded cereal crop.","storage":"Use dry, clean containers and monitor insects."},
 "chickpea": {"scientific_name":"Cicer arietinum","group":"Pulse","notes":"Chickpea is a protein-rich pulse; seed coat and insect damage affect quality.","storage":"Store dry and clean; prevent bruchid infestation."},
 "green gram": {"scientific_name":"Vigna radiata","group":"Pulse","notes":"Green gram (mung bean) is a protein-rich pulse.","storage":"Keep dry and inspect regularly for bruchids."},
 "black gram": {"scientific_name":"Vigna mungo","group":"Pulse","notes":"Black gram is an important pulse crop.","storage":"Store clean and dry in pest-resistant containers."},
 "lentils": {"scientific_name":"Lens culinaris","group":"Pulse","notes":"Lentils are protein-rich pulses with multiple seed coat colours.","storage":"Keep dry, cool and protected from insects."},
 "pigeon pea": {"scientific_name":"Cajanus cajan","group":"Pulse","notes":"Pigeon pea is a major tropical pulse crop.","storage":"Dry adequately and protect from storage pests."},
 "kidney beans": {"scientific_name":"Phaseolus vulgaris","group":"Pulse","notes":"Kidney bean is a pulse; safe cooking is important for some varieties.","storage":"Store dry, clean and pest-free."}
}

def get_knowledge(grain):
    key = grain.strip().lower()
    return GRAIN_DATA.get(key, {
        "scientific_name":"Not available",
        "group":"Grain",
        "notes":"Species-specific information has not yet been added.",
        "storage":"Use clean, dry, pest-controlled storage and follow local agricultural guidance."
    })

def investigate(payload):
    symptoms = payload.get("symptoms", [])
    return {
        "reported_symptoms": symptoms,
        "possible_causes": [
            {"cause":"Excess moisture / condensation","clues":"Dampness, caking, musty odour; confirm with moisture meter and inspection."},
            {"cause":"Storage insect activity","clues":"Holes, frass, webbing or live insects; inspect representative samples."},
            {"cause":"Fungal spoilage","clues":"Visible growth or musty odour; do not taste suspect grain. Lab testing may be required."},
            {"cause":"Mechanical damage","clues":"Cracks and broken kernels may result from harvesting, drying or handling."}
        ],
        "safety_note":"This is a differential checklist, not a diagnosis. Suspected mouldy grain should be isolated and assessed; visual appearance cannot rule out mycotoxins."
    }

def storage_advice(grain, quality, environment=None):
    environment = environment or {}
    advice = [
        "Store only clean, adequately dried grain.",
        "Use moisture-resistant, food-grade containers or suitable bags.",
        "Keep storage areas clean, ventilated as appropriate and protected from pests.",
        "Inspect representative samples regularly and record temperature and relative humidity."
    ]
    temp = environment.get("temperature_c")
    rh = environment.get("relative_humidity_percent")
    if isinstance(temp, (int, float)) and temp > 30:
        advice.append("Recorded temperature is high; reduce heat exposure and assess aeration/cooling options.")
    if isinstance(rh, (int, float)) and rh > 65:
        advice.append("Recorded relative humidity is high; prevent moisture ingress and monitor grain moisture.")
    if quality < 60:
        advice.append("Visual screening score is low: segregate the lot and arrange a closer inspection before storage or sale.")
    return {"grain":grain, "visual_quality_score":quality, "recommendations":advice,
            "shelf_life":"Not calculated: requires validated grain-specific data and measured moisture/storage history."}
