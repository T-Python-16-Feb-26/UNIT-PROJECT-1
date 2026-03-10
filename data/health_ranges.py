# نطاقات القيم الطبيعية لكل تحليل مع الأسماء المختلفة المستخدمة في التقارير
# وسّعت القائمة لتشمل الفحوصات الشائعة اللي تظهر في معظم التقارير

VALID_GENDERS = {"male", "female"}

AGE_GROUPS = {
    "child":  (0, 12),
    "teen":   (13, 17),
    "adult":  (18, 64),
    "senior": (65, 150),
}


def get_age_category(age):
    try:
        age_num = int(age)
        for group, (low, high) in AGE_GROUPS.items():
            if low <= age_num <= high:
                return group
    except Exception:
        pass
    return "adult"


RANGES = {

    # ── صورة الدم الكاملة CBC ─────────────────────────────────────────────
    "hemoglobin": {
        "display_name": "Hemoglobin",
        "unit": "g/dL",
        "category": "CBC",
        "source": "WHO: Haemoglobin concentrations for the diagnosis of anaemia, 2011. "
                  "https://www.who.int/publications/i/item/9789241501422",
        "ranges": {
            ("adult",  "male"):   (13.5, 17.5),
            ("adult",  "female"): (12.0, 16.0),
            ("teen",   "male"):   (12.0, 16.0),
            ("teen",   "female"): (11.5, 15.5),
            ("child",  "any"):    (11.0, 16.0),
            ("senior", "male"):   (12.5, 17.0),
            ("senior", "female"): (11.5, 15.5),
        }
    },

    "wbc": {
        "display_name": "WBC Count",
        "unit": "x10\u2079/L",
        "category": "CBC",
        "source": "Mayo Clinic Laboratories — Reference Ranges and Interpretive Data. "
                  "https://www.mayocliniclabs.com",
        "ranges": {("any", "any"): (4.0, 11.0)}
    },

    "platelets": {
        "display_name": "Platelet Count",
        "unit": "x10\u2079/L",
        "category": "CBC",
        "source": "Mayo Clinic Laboratories — Reference Ranges and Interpretive Data. "
                  "https://www.mayocliniclabs.com",
        "ranges": {("any", "any"): (150.0, 400.0)}
    },

    "mcv": {
        "display_name": "MCV",
        "unit": "fL",
        "category": "CBC",
        "source": "Mayo Clinic Laboratories — Reference Ranges and Interpretive Data. "
                  "https://www.mayocliniclabs.com",
        "ranges": {("any", "any"): (80.0, 100.0)}
    },

    "rdw": {
        "display_name": "RDW",
        "unit": "%",
        "category": "CBC",
        "source": "Mayo Clinic Laboratories — Reference Ranges and Interpretive Data. "
                  "https://www.mayocliniclabs.com",
        "ranges": {("any", "any"): (11.5, 14.5)}
    },

    # ── السكر والسكري ─────────────────────────────────────────────────────
    "glucose": {
        "display_name": "Fasting Glucose",
        "unit": "mmol/L",
        "category": "Metabolic",
        "source": "American Diabetes Association (ADA): Standards of Medical Care in Diabetes, 2023. "
                  "https://diabetesjournals.org/care/issue/46/Supplement_1",
        "ranges": {("any", "any"): (4.1, 5.9)}
    },

    "hba1c": {
        "display_name": "HbA1c",
        "unit": "%",
        "category": "Metabolic",
        "source": "American Diabetes Association (ADA): Standards of Medical Care in Diabetes, 2023. "
                  "Prediabetes: 5.7–6.4% | Diabetes: ≥6.5%. "
                  "https://diabetesjournals.org/care/issue/46/Supplement_1",
        "ranges": {("any", "any"): (4.0, 5.6)}
    },

    # ── وظائف الكلى ──────────────────────────────────────────────────────
    "creatinine": {
        "display_name": "Creatinine",
        "unit": "mg/dL",
        "category": "Kidney",
        "source": "Mayo Clinic Laboratories — Creatinine, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8622",
        "ranges": {
            ("adult", "male"):   (0.74, 1.35),
            ("adult", "female"): (0.59, 1.04),
            ("any",   "any"):    (0.60, 1.20),
        }
    },

    "urea": {
        "display_name": "Blood Urea (BUN)",
        "unit": "mg/dL",
        "category": "Kidney",
        "source": "Mayo Clinic Laboratories — Urea Nitrogen (BUN), Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/81430",
        "ranges": {("any", "any"): (7.0, 20.0)}
    },

    "uric_acid": {
        "display_name": "Uric Acid",
        "unit": "mg/dL",
        "category": "Kidney",
        "source": "Mayo Clinic Laboratories — Uric Acid, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8905",
        "ranges": {
            ("adult", "male"):   (3.4, 7.0),
            ("adult", "female"): (2.4, 6.0),
            ("any",   "any"):    (2.4, 7.0),
        }
    },

    # ── وظائف الكبد ──────────────────────────────────────────────────────
    "alt": {
        "display_name": "ALT (SGPT)",
        "unit": "U/L",
        "category": "Liver",
        "source": "American Association for the Study of Liver Diseases (AASLD). "
                  "Chalasani et al., Hepatology 2018. "
                  "https://aasldpubs.onlinelibrary.wiley.com/doi/10.1002/hep.29367",
        "ranges": {
            ("adult", "male"):   (7.0, 56.0),
            ("adult", "female"): (7.0, 45.0),
            ("any",   "any"):    (7.0, 56.0),
        }
    },

    "ast": {
        "display_name": "AST (SGOT)",
        "unit": "U/L",
        "category": "Liver",
        "source": "Mayo Clinic Laboratories — Aspartate Aminotransferase (AST), Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8360",
        "ranges": {("any", "any"): (10.0, 40.0)}
    },

    "alp": {
        "display_name": "ALP",
        "unit": "U/L",
        "category": "Liver",
        "source": "Mayo Clinic Laboratories — Alkaline Phosphatase, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8340",
        "ranges": {
            ("child", "any"): (40.0, 400.0),
            ("any",   "any"): (44.0, 147.0),
        }
    },

    "total_bilirubin": {
        "display_name": "Total Bilirubin",
        "unit": "mg/dL",
        "category": "Liver",
        "source": "Mayo Clinic Laboratories — Bilirubin, Total, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8448",
        "ranges": {("any", "any"): (0.1, 1.2)}
    },

    "albumin": {
        "display_name": "Albumin",
        "unit": "g/dL",
        "category": "Liver",
        "source": "Mayo Clinic Laboratories — Albumin, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8291",
        "ranges": {("any", "any"): (3.4, 5.4)}
    },

    # ── دهون الدم ─────────────────────────────────────────────────────────
    "total_cholesterol": {
        "display_name": "Total Cholesterol",
        "unit": "mg/dL",
        "category": "Lipids",
        "source": "American Heart Association (AHA) / ACC Guidelines, 2019. "
                  "Desirable: <200 | Borderline: 200–239 | High: ≥240. "
                  "https://www.heart.org/en/health-topics/cholesterol",
        "ranges": {("any", "any"): (0.0, 200.0)}
    },

    "ldl": {
        "display_name": "LDL Cholesterol",
        "unit": "mg/dL",
        "category": "Lipids",
        "source": "American Heart Association (AHA) / ACC Guidelines, 2019. "
                  "Optimal: <100 | Near Optimal: 100–129 | Borderline High: 130–159. "
                  "https://www.heart.org/en/health-topics/cholesterol",
        "ranges": {("any", "any"): (0.0, 130.0)}
    },

    "hdl": {
        "display_name": "HDL Cholesterol",
        "unit": "mg/dL",
        "category": "Lipids",
        "source": "American Heart Association (AHA) / ACC Guidelines, 2019. "
                  "Low risk (men): ≥40 | Low risk (women): ≥50. "
                  "https://www.heart.org/en/health-topics/cholesterol",
        "ranges": {
            ("any", "male"):   (40.0, 999.0),
            ("any", "female"): (50.0, 999.0),
            ("any", "any"):    (40.0, 999.0),
        }
    },

    "triglycerides": {
        "display_name": "Triglycerides",
        "unit": "mg/dL",
        "category": "Lipids",
        "source": "American Heart Association (AHA) / ACC Guidelines, 2019. "
                  "Normal: <150 | Borderline High: 150–199 | High: 200–499. "
                  "https://www.heart.org/en/health-topics/cholesterol",
        "ranges": {("any", "any"): (0.0, 150.0)}
    },

    # ── الغدة الدرقية ─────────────────────────────────────────────────────
    "tsh": {
        "display_name": "TSH",
        "unit": "mIU/L",
        "category": "Thyroid",
        "source": "American Thyroid Association (ATA) Guidelines, 2012. "
                  "Hypothyroidism: TSH >4.0 | Hyperthyroidism: TSH <0.4. "
                  "https://www.thyroid.org/professionals/ata-professional-guidelines",
        "ranges": {("any", "any"): (0.4, 4.0)}
    },

    # ── الفيتامينات والمعادن ──────────────────────────────────────────────
    "vitamin_d": {
        "display_name": "Vitamin D (25-OH)",
        "unit": "nmol/L",
        "category": "Vitamins",
        "source": "Endocrine Society Clinical Practice Guideline, 2011. "
                  "Deficient: <50 | Insufficient: 50–74 | Sufficient: 75–250. "
                  "Holick MF et al., J Clin Endocrinol Metab 2011. "
                  "https://doi.org/10.1210/jc.2011-0385",
        "ranges": {("any", "any"): (75.0, 250.0)}
    },

    "vitamin_b12": {
        "display_name": "Vitamin B12",
        "unit": "pg/mL",
        "category": "Vitamins",
        "source": "Mayo Clinic Laboratories — Vitamin B12 (Cobalamin), Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/9235",
        "ranges": {("any", "any"): (200.0, 900.0)}
    },

    "iron": {
        "display_name": "Serum Iron",
        "unit": "umol/L",
        "category": "Vitamins",
        "source": "Mayo Clinic Laboratories — Iron, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8624 "
                  "| WHO: Iron Deficiency Anaemia: Assessment, Prevention and Control, 2001.",
        "ranges": {
            ("adult", "male"):   (10.6, 28.3),
            ("adult", "female"): (6.6,  26.0),
            ("any",   "any"):    (9.0,  30.0),
        }
    },

    "ferritin": {
        "display_name": "Ferritin",
        "unit": "ug/L",
        "category": "Vitamins",
        "source": "Mayo Clinic Laboratories — Ferritin, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8679",
        "ranges": {
            ("adult", "male"):   (24.0, 336.0),
            ("adult", "female"): (11.0, 291.0),
            ("any",   "any"):    (10.0, 291.0),
        }
    },

    "calcium": {
        "display_name": "Calcium",
        "unit": "mg/dL",
        "category": "Vitamins",
        "source": "Mayo Clinic Laboratories — Calcium, Total, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8463",
        "ranges": {("any", "any"): (8.5, 10.5)}
    },

    "magnesium": {
        "display_name": "Magnesium",
        "unit": "mg/dL",
        "category": "Vitamins",
        "source": "Mayo Clinic Laboratories — Magnesium, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8664",
        "ranges": {("any", "any"): (1.7, 2.2)}
    },

    # ── الإلكتروليتات ─────────────────────────────────────────────────────
    "sodium": {
        "display_name": "Sodium",
        "unit": "mEq/L",
        "category": "Electrolytes",
        "source": "Mayo Clinic Laboratories — Sodium, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8803",
        "ranges": {("any", "any"): (136.0, 145.0)}
    },

    "potassium": {
        "display_name": "Potassium",
        "unit": "mEq/L",
        "category": "Electrolytes",
        "source": "Mayo Clinic Laboratories — Potassium, Serum. "
                  "https://www.mayocliniclabs.com/test-catalog/overview/8828",
        "ranges": {("any", "any"): (3.5, 5.0)}
    },
}

# بناء قاموس أسماء العرض من RANGES مباشرة
TEST_NAMES = {}
for key in RANGES:
    TEST_NAMES[key] = RANGES[key]["display_name"]

# قاموس الأسماء المختلفة لكل تحليل (عربي وإنجليزي)
ALIASES = {

    # الهيموجلوبين
    "hemoglobin":   "hemoglobin",
    "haemoglobin":  "hemoglobin",
    "hgb":          "hemoglobin",
    "hb":           "hemoglobin",
    "h.g.b":        "hemoglobin",
    "h.b":          "hemoglobin",
    "hbg":          "hemoglobin",
    "الهيموجلوبين": "hemoglobin",
    "الهيموغلوبين": "hemoglobin",
    "خضاب الدم":    "hemoglobin",

    # كريات الدم البيضاء
    "white blood cells":   "wbc",
    "leukocytes":          "wbc",
    "wbc":                 "wbc",
    "كريات الدم البيضاء":  "wbc",
    "خلايا الدم البيضاء":  "wbc",

    # الصفائح الدموية
    "platelet count":  "platelets",
    "platelets":       "platelets",
    "plt":             "platelets",
    "الصفائح الدموية": "platelets",
    "الصفيحات":        "platelets",

    # MCV و RDW
    "mean corpuscular volume":     "mcv",
    "mcv":                         "mcv",
    "red cell distribution width": "rdw",
    "rdw-cv":                      "rdw",
    "rdw":                         "rdw",

    # السكر
    "fasting blood sugar": "glucose",
    "fasting glucose":     "glucose",
    "blood sugar":         "glucose",
    "glucose":             "glucose",
    "gluc":                "glucose",
    "fbs":                 "glucose",
    "f.b.s":               "glucose",
    "سكر الدم الصائم":     "glucose",
    "السكر":               "glucose",
    "سكر":                 "glucose",

    # السكر التراكمي
    "glycated hemoglobin": "hba1c",
    "hemoglobin a1c":      "hba1c",
    "hba1c":               "hba1c",
    "a1c":                 "hba1c",
    "السكر التراكمي":      "hba1c",
    "الهيموجلوبين السكري": "hba1c",

    # الكرياتينين
    "serum creatinine": "creatinine",
    "creatinine":       "creatinine",
    "creat":            "creatinine",
    "كرياتينين المصل":  "creatinine",
    "الكرياتينين":      "creatinine",

    # اليوريا
    "blood urea nitrogen": "urea",
    "blood urea":          "urea",
    "urea":                "urea",
    "bun":                 "urea",
    "يوريا الدم":          "urea",
    "اليوريا":             "urea",

    # حمض اليوريك
    "serum uric acid": "uric_acid",
    "uric acid":       "uric_acid",
    "حمض اليوريك":     "uric_acid",
    "حمض البوليك":     "uric_acid",

    # ALT
    "alanine aminotransferase": "alt",
    "alanine transaminase":     "alt",
    "sgpt":                     "alt",
    "alt":                      "alt",
    "ناقلة أمين الألانين":      "alt",

    # AST
    "aspartate aminotransferase": "ast",
    "aspartate transaminase":     "ast",
    "sgot":                       "ast",
    "ast":                        "ast",

    # ALP
    "alkaline phosphatase": "alp",
    "alk phosphatase":      "alp",
    "alp":                  "alp",
    "الفوسفاتاز القلوية":   "alp",

    # البيليروبين
    "total bilirubin":   "total_bilirubin",
    "bilirubin total":   "total_bilirubin",
    "t.bilirubin":       "total_bilirubin",
    "البيليروبين الكلي": "total_bilirubin",

    # الألبومين
    "serum albumin": "albumin",
    "albumin":       "albumin",
    "الألبومين":     "albumin",

    # الكوليسترول الكلي
    "total cholesterol": "total_cholesterol",
    "cholesterol total": "total_cholesterol",
    "cholesterol":       "total_cholesterol",
    "chol":              "total_cholesterol",
    "الكوليسترول الكلي": "total_cholesterol",
    "الكولسترول":        "total_cholesterol",

    # LDL
    "ldl cholesterol":         "ldl",
    "low density lipoprotein": "ldl",
    "ldl-c":                   "ldl",
    "ldl":                     "ldl",
    "الكوليسترول الضار":       "ldl",

    # HDL
    "hdl cholesterol":          "hdl",
    "high density lipoprotein": "hdl",
    "hdl-c":                    "hdl",
    "hdl":                      "hdl",
    "الكوليسترول النافع":       "hdl",

    # الدهون الثلاثية
    "triglycerides":   "triglycerides",
    "triglyceride":    "triglycerides",
    "الدهون الثلاثية": "triglycerides",
    "ثلاثي الجليسريد": "triglycerides",

    # TSH
    "thyroid stimulating hormone":  "tsh",
    "tsh":                          "tsh",
    "هرمون الغدة الدرقية":          "tsh",
    "الهرمون المحفز للغدة الدرقية": "tsh",

    # فيتامين د
    "25-hydroxy vitamin d": "vitamin_d",
    "25-oh vit d":          "vitamin_d",
    "vitamin d":            "vitamin_d",
    "vit d3":               "vitamin_d",
    "vit-d3":               "vitamin_d",
    "vit.d":                "vitamin_d",
    "vit d":                "vitamin_d",
    "فيتامين د3":           "vitamin_d",
    "فيتامين د":            "vitamin_d",

    # فيتامين ب12
    "vitamin b12":  "vitamin_b12",
    "vit b12":      "vitamin_b12",
    "cobalamin":    "vitamin_b12",
    "b12":          "vitamin_b12",
    "فيتامين ب12":  "vitamin_b12",
    "فيتامين ب 12": "vitamin_b12",

    # الحديد
    "serum iron": "iron",
    "s.iron":     "iron",
    "s iron":     "iron",
    "iron":       "iron",
    "حديد المصل": "iron",
    "الحديد":     "iron",

    # الفيريتين
    "serum ferritin": "ferritin",
    "s.ferritin":     "ferritin",
    "s ferritin":     "ferritin",
    "ferritin":       "ferritin",
    "fer":            "ferritin",
    "مخزون الحديد":  "ferritin",
    "الفيريتين":     "ferritin",
    "فيريتين":       "ferritin",

    # الكالسيوم
    "serum calcium": "calcium",
    "total calcium": "calcium",
    "calcium":       "calcium",
    "الكالسيوم":     "calcium",

    # المغنيسيوم
    "serum magnesium": "magnesium",
    "magnesium":       "magnesium",
    "المغنيسيوم":      "magnesium",

    # الصوديوم
    "serum sodium": "sodium",
    "sodium":       "sodium",
    "الصوديوم":     "sodium",

    # البوتاسيوم
    "serum potassium": "potassium",
    "potassium":       "potassium",
    "البوتاسيوم":      "potassium",
}


def get_range(test_key, age_group, gender):
    """ترجع النطاق الطبيعي (low, high) لتحليل معين حسب الفئة العمرية والجنس."""
    entry = RANGES.get(test_key)
    if not entry:
        return None, None
    r = entry["ranges"]
    for g in (gender.lower(), "any"):
        val = r.get((age_group, g))
        if val:
            return val
    return next(iter(r.values())) if r else (None, None)


def get_source(test_key):
    """
    ترجع المصدر الطبي المعتمد للنطاق الطبيعي لأي تحليل.
    مفيدة عند السؤال: 'من وين جاءت هذه الأرقام؟'
    """
    entry = RANGES.get(test_key)
    if not entry:
        return "Source not available."
    return entry.get("source", "Source not available.")