import os
import shutil

# القائمة المسموح بها من الامتدادات
FILE_TYPES = {".pdf", ".jpg", ".jpeg", ".png"}


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORAGE_FOLDER = os.path.join(BASE_DIR, "reports")

def validate_file_path(path):
    """التأكد من أن الملف موجود وصيغته مدعومة قبل البدء"""
    full_path = os.path.abspath(path)

    if not os.path.isfile(full_path):
        raise FileNotFoundError(f"Missing file! Check the path: {full_path}")

    _, extension = os.path.splitext(full_path)
    if extension.lower() not in FILE_TYPES:
        allowed = ", ".join(sorted(FILE_TYPES))
        raise ValueError(f"Unsupported format: {extension}. Please use: {allowed}")

    return full_path

def copy_to_storage(source_path):
    """نسخ التقرير المرفوع إلى مجلد التقارير الخاص بالمشروع"""
    if not os.path.exists(STORAGE_FOLDER):
        os.makedirs(STORAGE_FOLDER)

    file_name = os.path.basename(source_path)
    destination = os.path.join(STORAGE_FOLDER, file_name)

    # التحقق عشان ما ننسخ الملف على نفسه إذا كان أصلاً في مجلد reports
    if os.path.abspath(source_path) != os.path.abspath(destination):
        shutil.copy2(source_path, destination)

    return destination

def select_file_via_gui():

    try:
        import tkinter as tk
        from tkinter import filedialog

        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)  

        chosen_path = filedialog.askopenfilename(
            title="Select Blood Test Report",
            filetypes=[
                ("Supported Files", "*.pdf *.jpg *.jpeg *.png"),
                ("All Files", "*.*")
            ]
        )
        root.destroy()
        return chosen_path if chosen_path else None

    except Exception as error:
        print(f"[System Error]: GUI selection failed: {error}")
        return None


def find_reports_recursive(target_path=STORAGE_FOLDER, current_depth=0, max_depth=3):
   
    if not os.path.isdir(target_path) or current_depth > max_depth:
        return []

    results = []
    try:
        for item in sorted(os.listdir(target_path)):
            full_item_path = os.path.join(target_path, item)

            if os.path.isfile(full_item_path):
                ext = os.path.splitext(full_item_path)[1].lower()
                if ext in FILE_TYPES:
                    results.append(os.path.abspath(full_item_path))

            elif os.path.isdir(full_item_path):
                # استدعاء الدالة لنفسها للبحث في المجلدات الفرعية
                found_sub = find_reports_recursive(full_item_path, current_depth + 1, max_depth)
                results.extend(found_sub)

    except PermissionError:
        pass # تجاهل المجلدات التي لا نملك صلاحية دخولها

    return results