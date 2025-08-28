#!/bin/bash

# Đường dẫn tuyệt đối đến các folder/file nguồn
SRC_DATA="/media/nlg/CE9DB670E677A5C9/DATA/ShapeNet55"
SRC_MODELS="/media/nlg/CE9DB670E677A5C9/DATA/scanobjectnn"
SRC_CONFIG="/media/nlg/CE9DB670E677A5C9/DATA/modelnet40"

# Đường dẫn đích nơi sẽ tạo symlink
DEST_DATA="/media/nlg/CE9DB670E677A5C9/2025/PointMamba/data/ShapeNet55-34"
DEST_MODELS="/media/nlg/CE9DB670E677A5C9/2025/PointMamba/data/ScanObjectNN"
DEST_CONFIG="/media/nlg/CE9DB670E677A5C9/2025/PointMamba/data/ModelNet"

# Hàm tạo symlink nếu chưa có folder/ folder trống
create_symlink() {
    local src=$1
    local dest=$2

    if [ -L "$dest" ]; then
        echo "Symlink $dest đã tồn tại."
    elif [ -d "$dest" ] && [ -z "$(ls -A "$dest")" ]; then
        echo "Thư mục $dest trống. Xóa và tạo symlink."
        rmdir "$dest"
        ln -s "$src" "$dest"
        echo "Đã tạo symlink: $dest -> $src"
    elif [ -e "$dest" ]; then
        echo "Cảnh báo: $dest đã tồn tại (không phải symlink). Bỏ qua!"
    else
        ln -s "$src" "$dest"
        echo "Đã tạo symlink: $dest -> $src"
    fi
}


# Tạo các symlink
create_symlink "$SRC_DATA" "$DEST_DATA"
create_symlink "$SRC_MODELS" "$DEST_MODELS"
create_symlink "$SRC_CONFIG" "$DEST_CONFIG"

echo "✅ Hoàn tất tạo symlink."
