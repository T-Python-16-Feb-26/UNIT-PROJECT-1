import re
from data.health_ranges import ALIASES

sorted_aliases = sorted(ALIASES.keys(), key=len, reverse=True)


def extract_tests_from_text(report_text):
    
    results = {}

    lines = []
    for ln in report_text.split('\n'):
        if ln.strip():
            lines.append(ln.strip())

    for i in range(len(lines)):
        line = lines[i]
        clean = line.lower().strip()

        for alias in sorted_aliases:
            key = ALIASES[alias]

            # ما نكرر التحليل إذا وجدناه مسبقاً
            if key in results:
                continue

            escaped = re.escape(alias)
            alias_match = re.search(r'\b' + escaped + r'\b', clean, re.IGNORECASE)
            if not alias_match:
                continue

          
            part_before = clean[:alias_match.start()]
            part_after  = clean[alias_match.end():]
            has_numbers_outside = bool(re.search(r'[0-9]', part_before + part_after))

            if has_numbers_outside:
                # النتيجة في نفس السطر مع الاسم
                # نحذف الأرقام اللي بينهم شرطة (مثل 9 - 30) عشان ما تُحسب كنتيجة
                cleaned_before = re.sub(r'\b\d+\.?\d*\s*[-\u2013]\s*\d+\.?\d*\b', '', part_before)
                cleaned_before = re.sub(r'\b(low|high|normal)\b', '', cleaned_before, flags=re.IGNORECASE)
                nums_before = re.findall(r'\b(\d+\.?\d*)\b', cleaned_before)

                if nums_before:
                    results[key] = float(nums_before[0])
                else:
                    nums_after = re.findall(r'\b(\d+\.?\d*)\b', part_after)
                    if nums_after:
                        results[key] = float(nums_after[0])
                    else:
                  
                        for back in range(1, 5):
                            if i - back < 0:
                                break
                            prev_line = lines[i - back].strip()
                            if not re.search(r'[0-9]', prev_line):
                                continue
                            temp = re.sub(r'\b\d+\.?\d*\s*[-\u2013]\s*\d+\.?\d*\b', '', prev_line.lower())
                            temp = re.sub(r'\b(low|high|normal)\b', '', temp, flags=re.IGNORECASE)
                            prev_nums = re.findall(r'\b(\d+\.?\d*)\b', temp)
                            if prev_nums:
                                results[key] = float(prev_nums[0])
                                break
            else:
             
                found = False
                for fwd in range(1, 5):
                    if i + fwd >= len(lines):
                        break
                    next_line = lines[i + fwd].strip()
                    # نوقف البحث إذا وصلنا لاسم تحليل آخر (سطر بدون أرقام)
                    if not re.search(r'[0-9]', next_line):
                        break
                
                    temp = re.sub(r'\b\d+\.?\d*\s*[-\u2013]\s*\d+\.?\d*\b', '', next_line.lower())
                    temp = re.sub(r'\b(low|high|normal)\b', '', temp, flags=re.IGNORECASE)
                    next_nums = re.findall(r'\b(\d+\.?\d*)\b', temp)
                    if next_nums:
                        results[key] = float(next_nums[0])
                        found = True
                        break
            
                if not found:
                    for back in range(1, 5):
                        if i - back < 0:
                            break
                        prev_line = lines[i - back].strip()
                        if not re.search(r'[0-9]', prev_line):
                            continue
                        temp = re.sub(r'\b\d+\.?\d*\s*[-\u2013]\s*\d+\.?\d*\b', '', prev_line.lower())
                        temp = re.sub(r'\b(low|high|normal)\b', '', temp, flags=re.IGNORECASE)
                        prev_nums = re.findall(r'\b(\d+\.?\d*)\b', temp)
                        if prev_nums:
                            results[key] = float(prev_nums[0])
                            break

            break

    return results