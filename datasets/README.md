## Thư mục datasets

Chứa các mô-đun tải dữ liệu điểm 3D, tiền xử lý và tiện ích I/O.

- **ModelNetDataset.py**: Dataset cho ModelNet40 (toàn bộ).
- **ModelNetDatasetFewShot.py**: Dataset cho thiết lập few-shot của ModelNet40.
- **ScanObjectNNDataset.py**: Dataset cho ScanObjectNN (các split: objectbg, objectonly, hardest).
- **ShapeNet55Dataset.py**: Dataset cho ShapeNet-55 (tiền huấn luyện).
- **build.py**: Hàm/factory xây dựng dataset theo tên trong config.
- **data_transforms.py**: Các phép biến đổi: lấy mẫu, jitter, xoay, chuẩn hóa, v.v.
- **generate_few_shot_data.py**: Script tạo chỉ mục few-shot từ dữ liệu gốc.
- **io.py**: Hàm đọc/ghi dữ liệu (h5, npy, dat) và tiện ích đường dẫn.
- **__init__.py**: Xuất các dataset/factory để import ngắn gọn.

Sử dụng: cấu hình dataset qua `cfgs/dataset_configs/*.yaml` và chọn trong `cfgs/*.yaml` chính. Các runner trong `tools/` sẽ gọi `datasets.build` để tạo dataloader.

## Thư mục datasets

Chứa các mô-đun tải dữ liệu, chuyển đổi và tiện ích vào DataLoader.

- **ModelNetDataset.py**: Dataset cho ModelNet40.
- **ModelNetDatasetFewShot.py**: Biến thể few-shot của ModelNet40.
- **ScanObjectNNDataset.py**: Dataset cho ScanObjectNN (các split objectbg/objectonly/hardest).
- **ShapeNet55Dataset.py**: Dataset cho ShapeNet-55 (tiền huấn luyện).
- **data_transforms.py**: Các phép biến đổi điểm (chuẩn hoá, jitter, rotate, sampling...).
- **build.py**: Hàm/factory để khởi tạo dataset theo config `cfgs/`.
- **io.py**: Hàm đọc/ghi dữ liệu từ `.dat`, `.h5`, `.npy`.
- **generate_few_shot_data.py**: Script tạo/chọn tập few-shot từ dữ liệu gốc.
- **__init__.py**: Xuất public API cho package.

Sử dụng: các runner trong `tools/` sẽ gọi `datasets.build` dựa trên YAML để tạo Dataset và DataLoader tương ứng.


