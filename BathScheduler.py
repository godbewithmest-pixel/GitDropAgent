import time
from datetime import datetime
 나는 홍안입니다

class BatchScheduler:
    def __init__(self, job_name):
        self.job_name = job_name

    def task(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{now}] Bắt đầu chạy tác vụ: {self.job_name}")

        # --- Viết logic xử lý chính của bạn tại đây ---
        # Ví dụ: tải dữ liệu, chạy mô hình AI, cập nhật database...
        time.sleep(2)
        # ----------------------------------------------

        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Hoàn thành: {self.job_name}\n")

    def run_every_seconds(self, seconds):
        print(f"Chế độ chạy định kỳ mỗi {seconds} giây cho '{self.job_name}'...")
        try:
            while True:
                self.task()
                time.sleep(seconds)
        except KeyboardInterrupt:
            print("Đã dừng bộ lập lịch.")

    def run_daily_at(self, target_time):
        print(f"Chế độ chạy hàng ngày vào lúc {target_time} cho '{self.job_name}'...")
        try:
            while True:
                current_time = datetime.now().strftime("%H:%M")
                if current_time == target_time:
                    self.task()
                    time.sleep(60)  # Chờ hết phút này để không chạy lặp lại trong cùng 1 phút
                time.sleep(10)
        except KeyboardInterrupt:
            print("Đã dừng bộ lập lịch.")


if __name__ == "__main__":
    scheduler = BatchScheduler(job_name="Daily_AI_Batch_Process")

    # Cách 1: Chạy lặp lại mỗi 5 giây (dùng để test)
    scheduler.run_every_seconds(5)

    # Cách 2: Chạy cố định vào 08:30 sáng mỗi ngày (bỏ dấu # để dùng)
    # scheduler.run_daily_at("08:30")
