## Thư mục utils

Tiện ích chung dùng xuyên suốt huấn luyện và đánh giá.

- **AverageMeter.py**: Theo dõi giá trị trung bình/hiện tại của metric.
- **checkpoint.py**: Lưu/khôi phục checkpoint, quản lý best model.
- **config.py**: Hợp nhất cấu hình từ YAML và CLI.
- **dist_utils.py**: Hỗ trợ huấn luyện phân tán (DDP, seed, barrier, all_gather...).
- **logger.py**: Thiết lập logger, TensorBoard writer.
- **misc.py**: Hàm linh tinh (đặt seed, to_device, timing, ...).
- **parser.py**: Parser tham số dòng lệnh.
- **registry.py**: Đăng ký/lấy factory cho model/dataset/optimizer.


