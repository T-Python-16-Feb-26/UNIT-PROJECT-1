
from utils.colors import Color, bold, red, yellow, dim


_ADVICE: dict = {

    ("hemoglobin", "low"):  "Possible anemia. Check iron and ferritin levels.",
    ("hemoglobin", "high"): "High hemoglobin may indicate dehydration or polycythemia.",
    ("wbc", "high"):        "High WBC count - potential infection or inflammation.",
    ("wbc", "low"):         "Low WBC count - immune system may be weakened. Consult a doctor.",
    ("platelets", "low"):   "Low platelets (Thrombocytopenia) - risk of bleeding.",
    ("platelets", "high"):  "High platelets - may indicate inflammation or blood condition.",
    ("mcv", "low"):         "Low MCV - often associated with iron deficiency or thalassemia.",
    ("mcv", "high"):        "High MCV - may indicate Vitamin B12 or Folate deficiency.",
    ("rdw", "high"):        "High RDW - variation in cell size. Further testing advised.",
    

    ("glucose", "high"):    "High glucose - Fasting HbA1c test recommended for diabetes screening.",
    ("glucose", "low"):     "Low glucose (Hypoglycemia) - Consume simple carbs if symptomatic.",
    ("hba1c", "high"):      "HbA1c > 5.6% is pre-diabetic; > 6.5% indicates diabetes.",
    ("insulin", "high"):    "High insulin - potential indicator of insulin resistance.",
    

    ("creatinine", "high"): "Elevated creatinine - possible kidney function impairment.",
    ("creatinine", "low"):  "Low creatinine - may indicate low muscle mass or malnutrition.",
    ("urea", "high"):       "High BUN - often caused by dehydration or kidney stress.",
    ("uric_acid", "high"):  "High uric acid - associated with gout or kidney stones.",
 
    ("alt", "high"):        "Elevated ALT - indicates liver stress or fatty liver.",
    ("ast", "high"):        "Elevated AST - potential liver or muscle tissue damage.",
    ("alp", "high"):        "Elevated ALP - check liver, bone, or bile duct health.",
    ("total_bilirubin", "high"): "High bilirubin - may cause jaundice. Consult a physician.",
    ("albumin", "low"):     "Low albumin - potential malnutrition, liver, or kidney issue.",
    
  
    ("ldl", "high"):        "High LDL (Bad Cholesterol) - increases cardiovascular risk.",
    ("hdl", "low"):         "Low HDL (Good Cholesterol) - increases cardiovascular risk.",
    ("triglycerides", "high"): "High triglycerides - linked to obesity and heart health.",
    ("total_cholesterol", "high"): "Total Cholesterol > 200 mg/dL - Review your diet and lifestyle.",
    
  
    ("tsh", "high"):        "High TSH - indicative of Hypothyroidism (underactive thyroid).",
    ("tsh", "low"):         "Low TSH - indicative of Hyperthyroidism (overactive thyroid).",
    

    ("vitamin_d", "low"):   "Low Vitamin D is extremely common. Discuss supplements with your doctor.",
    ("vitamin_b12", "low"): "Low B12 - can cause fatigue and neurological symptoms.",
    ("iron", "low"):        "Low Iron - ferritin and TIBC tests recommended for full profile.",
    ("calcium", "low"):     "Low calcium - may cause muscle cramps or bone weakness.",
    ("magnesium", "low"):   "Low magnesium - often linked to fatigue and muscle spasms.",
    
    
    ("potassium", "low"):   "Low Potassium - critical for heart rhythm. Consult a doctor immediately.",
    ("potassium", "high"):  "High Potassium - can be dangerous for heart rhythm.",
}


_SANITY_LIMITS: dict = {
    "hemoglobin": (1.0, 25.0),
    "glucose":    (20.0, 700.0),
    "hba1c":      (3.0, 20.0),
    "creatinine": (0.1, 20.0),
    "sodium":     (100.0, 180.0),
    "potassium":  (1.5, 9.0),
    "vitamin_d":  (1.0, 300.0),
}

def _is_suspicious_value(key: str, value: float) -> bool:
    limits = _SANITY_LIMITS.get(key)
    if not limits: return False
    lo, hi = limits
    return value < lo or value > hi

def generate_health_alerts(results: list) -> list:
    """
    Parses analysis results and generates user-friendly alerts.
    Filters out suspicious values that might be OCR errors.
    """
    alerts = []

    for r in results:
    
        if _is_suspicious_value(r.key, r.value):
            alerts.append(
                f"  ⚠️  {bold(r.display_name)}: Value {bold(str(r.value))} "
                f"{r.unit} {dim('seems unrealistic - please verify with the original file.')}"
            )
            continue

        if r.status == "normal":
            continue

        direction = "low" if "low" in r.status else "high"
        advice = _ADVICE.get((r.key, direction), "Consult your physician for details.")

        icon = "🔴" if "critical" in r.status else "🟡"
        color_fn = red if "critical" in r.status else yellow
        status_text = r.status.upper().replace('_', ' ')

        alert_line = f"  {icon} {bold(r.display_name)} — {status_text}\n     {color_fn(advice)}"
        alerts.append(alert_line)

    return alerts