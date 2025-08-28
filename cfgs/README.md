## Thư mục cfgs

Thư mục này chứa các tệp cấu hình YAML dùng để tiền huấn luyện, fine-tune và few-shot. Bạn có thể chỉ định đường dẫn tới các file này qua tham số `--cfg` khi chạy `main.py` hoặc các runner trong `tools/`.

- **pretrain.yaml**: Cấu hình cho tiền huấn luyện trên dữ liệu lớn (như ShapeNet55).
- **finetune_modelnet.yaml**: Cấu hình fine-tune trên ModelNet40.
- **finetune_scan_objbg.yaml / finetune_scan_objonly.yaml / finetune_scan_hardest.yaml**: Cấu hình fine-tune trên các biến thể của ScanObjectNN.
- **fewshot.yaml**: Cấu hình cho thiết lập few-shot (số lượng mẫu mỗi lớp, cách chia tập,...).

### dataset_configs/
Các tệp YAML mô tả dataset cụ thể và đường dẫn dữ liệu:

- **ModelNet40.yaml, ModelNet40FewShot.yaml**: Siêu tham số và thiết lập cho ModelNet40 (đầy đủ và few-shot).
- **ScanObjectNN_objectbg.yaml, ScanObjectNN_objectonly.yaml, ScanObjectNN_hardest.yaml**: Cấu hình cho các split của ScanObjectNN.
- **ShapeNet-55.yaml**: Cấu hình cho ShapeNet55.

Gợi ý: Sao chép một file YAML gần với tác vụ của bạn và chỉnh sửa siêu tham số (batch size, lr, đường dẫn dữ liệu) trước khi chạy.


