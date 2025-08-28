## Thư mục tools

Script chạy huấn luyện/đánh giá và builder tiện ích.

- **runner.py**: Vòng lặp huấn luyện/đánh giá chung (train/val/test), logging, checkpoint.
- **runner_pretrain.py**: Thiết lập tiền huấn luyện (dataset, loss, lịch LR) dùng cho pretrain.
- **runner_finetune.py**: Thiết lập fine-tune trên downstream (ModelNet40/ScanObjectNN).
- **builder.py**: Hàm dựng model/optimizer/scheduler/dataloader từ config hợp nhất.
- **__init__.py**: Xuất các API chính.

Chạy nhanh:

```bash
python main.py --cfg cfgs/pretrain.yaml
python main.py --cfg cfgs/finetune_modelnet.yaml
```


