## Thư mục models

Các thành phần mô hình PointMamba và logic xây dựng.

- **point_mamba_scan.py**: Kiến trúc chính cho học chuỗi/scan trên điểm (biến thể Mamba cho point cloud).
- **block.py**: Định nghĩa block mô hình cơ bản (chuẩn hóa, MLP, attention/mixer nếu có).
- **block_scan.py**: Block với cơ chế scan/hilbert cho xử lý tuần tự điểm.
- **hilbert.py**: Tiện ích sắp xếp theo đường cong Hilbert/không gian để tuần tự hóa điểm.
- **build.py**: Factory tạo mô hình theo tên trong cấu hình.
- **serialization.py**: Lưu/tải trọng số, tiện ích chuyển đổi checkpoint.
- **__init__.py**: Xuất các lớp/hàm chính để import gọn.

Mẹo: đổi kích thước đầu vào/số lớp trong `cfgs/*.yaml`; `tools/builder.py` gọi `models.build` để dựng model.


