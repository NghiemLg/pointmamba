import argparse
import os
import pickle
import numpy as np
import h5py
import pandas as pd
import open3d as o3d

def read_data(file_path):
    """
    Tự động phân loại và đọc dữ liệu từ file dựa trên phần mở rộng.
    Trả về mảng NumPy [N, 3] chứa tọa độ x, y, z.
    """
    ext = os.path.splitext(file_path)[1].lower()  # Lấy phần mở rộng file
    
    if ext == '.pkl':
        with open(file_path, 'rb') as f:
            data = pickle.load(f)
        if isinstance(data, dict):
            points = np.column_stack((data.get('x', []), data.get('y', []), data.get('z', [])))
        else:
            points = data  # Giả sử là mảng NumPy [N, 3]
    
    elif ext == '.h5':
        with h5py.File(file_path, 'r') as f:
            # Giả sử dataset 'points' chứa [N, 3]; thay đổi nếu cần
            if 'points' in f:
                points = f['points'][:]
            else:
                raise ValueError("Dataset 'points' không tồn tại trong file .h5. Kiểm tra cấu trúc file.")
    
    elif ext == '.npy':
        points = np.load(file_path)
    
    elif ext == '.dat':
        # Giả sử .dat là văn bản với cột x, y, z; nếu nhị phân, chỉnh sửa ở đây
        try:
            data = pd.read_csv(file_path, delim_whitespace=True, names=['x', 'y', 'z'])
            points = data[['x', 'y', 'z']].to_numpy()
        except:
            # Nếu nhị phân, giả sử float32, 3 cột
            points = np.fromfile(file_path, dtype=np.float32).reshape(-1, 3)
    
    else:
        raise ValueError(f"Định dạng file '{ext}' không được hỗ trợ. Chỉ hỗ trợ .pkl, .h5, .npy, .dat.")
    
    # Kiểm tra hình dạng dữ liệu
    if points.ndim != 2 or points.shape[1] < 3:
        raise ValueError("Dữ liệu phải là mảng 2D với ít nhất 3 cột (x, y, z).")
    
    return points[:, :3]  # Chỉ lấy 3 cột đầu tiên nếu có thừa

def visualize_point_cloud(points):
    """
    Tạo và hiển thị PointCloud bằng Open3D.
    """
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points)
    
    # Tùy chọn: Ước lượng normals để hiển thị tốt hơn (nếu cần)
    pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
    
    # Hiển thị
    o3d.visualization.draw_geometries([pcd], window_name="Đám mây điểm 3D")

def main():
    # Thiết lập argparse
    parser = argparse.ArgumentParser(description="Script đọc và trực quan hóa dữ liệu 3D từ file bằng Open3D.")
    parser.add_argument('--data_path', type=str, required=True, help="Đường dẫn đến file dữ liệu (.pkl, .h5, .npy, .dat)")
    
    args = parser.parse_args()
    
    try:
        # Đọc dữ liệu
        points = read_data(args.data_path)
        print(f"Đọc thành công file: {args.data_path}")
        print(f"Số lượng điểm: {points.shape[0]}")
        
        # Trực quan hóa
        visualize_point_cloud(points)
    except Exception as e:
        print(f"Lỗi: {str(e)}")

if __name__ == "__main__":
    main()