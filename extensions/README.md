## Thư mục extensions

Các phép toán GPU tùy chỉnh cho point cloud.

- **chamfer_dist/**: Cài đặt CUDA cho Chamfer Distance.
  - `chamfer.cu`, `chamfer_cuda.cpp`, `setup.py`, thư mục `build/` chứa .so đã biên dịch.
- **emd/**: Earth Mover's Distance (EMD) CUDA.
  - `cuda/emd_kernel.cu`, `emd.cpp`, `emd.py`, `setup.py`, thư mục `build/` chứa .so.

Cài đặt lại khi thay đổi môi trường:

```bash
cd extensions/chamfer_dist && python setup.py install --user
cd ../emd && python setup.py install --user
```


