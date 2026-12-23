import torch

def check_cuda_setup():
    print("=== KIỂM TRA CẤU HÌNH CUDA & GPU ===")
    cuda_available = torch.cuda.is_available()
    print(f"CUDA khả dụng: {cuda_available}")

    if cuda_available:
        device_count = torch.cuda.device_count()
        current_device = torch.cuda.current_device()
        device_name = torch.cuda.get_device_name(current_device)
        cuda_version = torch.version.cuda

        print(f"Số lượng GPU: {device_count}")
        print(f"GPU đang dùng: {device_name}")
        print(f"Phiên bản CUDA: {cuda_version}")
        
        # Thử cấp phát một tensor nhỏ trên GPU để xác nhận hoạt động ổn định
        test_tensor = torch.tensor([1.0, 2.0, 3.0]).to("cuda")
        print(f"[OK] Kiểm tra tính toán GPU thành công: {test_tensor.device}")
        return True
    else:
        print("[CẢNH BÁO] Không tìm thấy GPU CUDA. Hệ thống sẽ chạy bằng CPU.")
        return False

if __name__ == "__main__":
    check_cuda_setup()
