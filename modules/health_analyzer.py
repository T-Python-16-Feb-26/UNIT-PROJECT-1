# محرك التحليل الطبي - يصنّف كل نتيجة ويرتبها حسب الأهمية

from dataclasses import dataclass
from data.health_ranges import RANGES, get_range

# حدود منطقية للقيم الطبية - إذا طلعت قيمة برّا هذا النطاق غالباً خطأ OCR
_VALUE_SANITY = {
    "hemoglobin": (1.0,   25.0),
    "glucose":    (20.0,  700.0),
    "creatinine": (0.1,   20.0),
    "sodium":     (100.0, 180.0),
    "potassium":  (1.5,   9.0),
    "vitamin_d":  (1.0,   300.0),
}


@dataclass
class TestResult:
    """يمثل نتيجة تحليل واحد بعد المعالجة."""
    key:          str
    display_name: str
    value:        float
    unit:         str
    status:       str
    normal_low:   float
    normal_high:  float
    category:     str
    is_suspicious: bool = False


def _sanity_check(key, value):
    """نتحقق إن القيمة منطقية طبياً وما هي خطأ من الالـ OCR."""
    limits = _VALUE_SANITY.get(key)
    if not limits:
        return True
    lo, hi = limits
    return lo <= value <= hi


def _classify(value, low, high):
    """
    نصنّف القيمة إلى: طبيعي، منخفض، مرتفع، أو حرج.

    """
    if low is None or high is None:
        return "normal"

    span = high - low

  
    # يعني القيمة تُعتبر حرجة فقط إذا تجاوزت النطاق  
    crit = span

    if value < low - crit:
        return "critical_low"
    elif value < low:
        return "low"
    elif value > high + crit:
        return "critical_high"
    elif value > high:
        return "high"
    return "normal"


def run_analysis(values, gender, age_group):
    """
    تأخذ قيم التحاليل وتحللها وترجع قائمة مرتبة حسب الأهمية.
    الأولوية: قيم مريبة > حرجة > غير طبيعية > طبيعية.
    """
    results = []
    unknown_tests = []

    for key, value in values.items():
        entry = RANGES.get(key)
        if not entry:
            unknown_tests.append(key)
            continue

        suspicious = not _sanity_check(key, value)
        low, high  = get_range(key, age_group, gender)

        if suspicious:
            status = "suspicious"
        elif low is None and high is None:
            status = "normal"
        else:
            status = _classify(value, low, high)

        results.append(TestResult(
            key=key,
            display_name=entry["display_name"],
            value=value,
            unit=entry["unit"],
            status=status,
            normal_low=low,
            normal_high=high,
            category=entry["category"],
            is_suspicious=suspicious,
        ))

    # نرتب: المريب أولاً، ثم الحرج، ثم غير الطبيعي، ثم الطبيعي
    priority_map = {
        "suspicious":    0,
        "critical_high": 1,
        "critical_low":  1,
        "high":          2,
        "low":           2,
        "normal":        3,
    }

    results.sort(key=lambda r: (priority_map.get(r.status, 9), r.category))

    if unknown_tests:
        from utils.colors import dim, yellow
        print(f"\n  {dim('ℹ unrecognized tests in report')} {yellow(', '.join(unknown_tests))}") # كنت ابغا اسوي المشروع بالعربي!
    return results