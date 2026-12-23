import sys
import platform
import importlib

REQUIRED_PACKAGES = [
    "numpy",
    "pandas",
    "torch",
    "cv2",          # opencv-python
    "transformers", # HuggingFace RoBERTa
    "ultralytics"   # YOLOv8/v11
]

def check_dev_environment():
    print("=== KIỂM TRA MÔI TRƯỜNG PHÁT TRIỂN (DEV ENV) ===")
    print(f"Hệ điều hành: {platform.system()} {platform.release()}")
    print(f"Phiên bản Python: {sys.version.split()[0]}\n")

    missing = []
    for pkg in REQUIRED_PACKAGES:
        try:
            module = importlib.import_module(pkg)
            version = getattr(module, "__version__", "Đã cài đặt")
            print(f"[OK] {pkg:<15}: {version}")
        except ImportError:
            print(f"[THIẾU] {pkg:<12}: Chưa được cài đặt!")
            missing.append(pkg)

    print("-" * 45)
    if missing:
        print(f"[CẢNH BÁO] Cần cài đặt thêm: {', '.join(missing)}")
        return False
    print("[THÀNH CÔNG] Toàn bộ môi trường đã sẵn sàng!")
    return True

if __name__ == "__main__":
    check_dev_environment()
