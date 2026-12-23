import os
import pandas as pd

def check_file_exists(self):
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {self.file_path}")
        print(f"[OK] Tệp tồn tại: {self.file_path}")
        return True

 # 2. Kiểm tra các cột bắt buộc
        missing_cols = [col for col in self.required_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Thiếu các cột bắt buộc: {missing_cols}")
>>>>>>> 816c5a0d1576a66e69a8b7f9d3413102c9a42c47

class ValidationCheck:
    def __init__(self, file_path, required_columns=None):
        self.file_path = file_path
        self.required_columns = required_columns or []

    def check_file_exists(self):
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Không tìm thấy tệp dữ liệu: {self.file_path}")
        print(f"[OK] Tệp tồn tại: {self.file_path}")
        return True

    def check_data_integrity(self, df):
        # 1. Kiểm tra dữ liệu rỗng
        if df.empty:
            raise ValueError("Tệp dữ liệu bị rỗng!")

        # 2. Kiểm tra các cột bắt buộc
        missing_cols = [col for col in self.required_columns if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Thiếu các cột bắt buộc: {missing_cols}")

        # 3. Kiểm tra giá trị bị thiếu (Null/NaN)
        null_counts = df.isnull().sum().sum()
        if null_counts > 0:
            print(f"[CẢNH BÁO] Phát hiện {null_counts} ô bị thiếu dữ liệu (NaN).")
        else:
            print("[OK] Không có dữ liệu bị thiếu (NaN).")

        print("[OK] Hoàn tất kiểm tra tính hợp lệ của dữ liệu.")
        return True

    def run(self):
        self.check_file_exists()
        df = pd.read_csv(self.file_path)
        return self.check_data_integrity(df)


if __name__ == "__main__":
    # Ví dụ kiểm tra file CSV đầu vào cho mô hình AI
    validator = ValidationCheck(
        file_path="data/input.csv",
        required_columns=["id", "text", "label"]
    )
    try:
        validator.run()
    except Exception as e:
        print(f"[LỖI VALIDATION] {e}")