

class Color:
    RESET   = "\033[0m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    BG_RED    = "\033[41m"
    BG_GREEN  = "\033[42m"
    BG_YELLOW = "\033[43m"


def colorize(text, code):
    return f"{code}{text}{Color.RESET}"

def bold(text):    return colorize(text, Color.BOLD)
def dim(text):     return colorize(text, Color.DIM)
def red(text):     return colorize(text, Color.RED)
def green(text):   return colorize(text, Color.GREEN)
def yellow(text):  return colorize(text, Color.YELLOW)
def cyan(text):    return colorize(text, Color.CYAN)
def magenta(text): return colorize(text, Color.MAGENTA)
def blue(text):    return colorize(text, Color.BLUE)


# رسائل النظام
def success_msg(msg): return f"  {green('✓')}  {green(msg)}"
def error_msg(msg):   return f"  {red('✗')}  {red('Error: ' + msg)}"
def warning_msg(msg): return f"  {yellow('⚠')}  {yellow(msg)}"
def info_msg(msg):    return f"  {cyan('ℹ')}  {msg}"
def label_text(k, v): return f"  {bold(k)}: {v}"


# تصنيفات حالة النتيجة للـ Badge
NORMAL_CATS  = {"NORMAL", "DESIRABLE"}
WARNING_CATS = {"ELEVATED", "BORDERLINE", "INSUFFICIENT", "PREDIABETES"}
DANGER_CATS  = {"HIGH", "LOW", "DEFICIENT", "DIABETES"}


def status_badge(category):
    """تعرض شارة ملونة تبيّن حالة نتيجة التحليل."""
    upper = category.upper()
    if upper in NORMAL_CATS:
        return f" {Color.BG_GREEN}{Color.WHITE}{Color.BOLD} {upper} {Color.RESET} "
    elif upper in WARNING_CATS:
        return f" {Color.BG_YELLOW}{Color.WHITE}{Color.BOLD} {upper} {Color.RESET} "
    elif upper in DANGER_CATS:
        return f" {Color.BG_RED}{Color.WHITE}{Color.BOLD} {upper} {Color.RESET} "
    return f" [{upper}] "


def banner(text, color=Color.CYAN):
  
    border = colorize("═" * 54, color)
    return f"\n{border}\n  {colorize(text, Color.BOLD + color)}\n{border}"


def section(text, color=Color.BLUE):
  
    divider = colorize("─" * 54, color)
    return f"\n{divider}\n  {colorize(text, Color.BOLD + color)}\n{divider}"


def line(color=Color.BLUE):
 
    return colorize("─" * 54, color)