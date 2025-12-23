# 🏢 Hệ Thống Quản Lý Nhân Viên

Ứng dụng quản lý nhân viên được xây dựng bằng Python với giao diện Tkinter và lưu trữ dữ liệu trên MongoDB.

## ✨ Tính năng

- ➕ **Thêm nhân viên**: Thêm mới nhân viên với đầy đủ thông tin
- ✏️ **Sửa thông tin**: Cập nhật thông tin nhân viên
- 🗑️ **Xóa nhân viên**: Xóa nhân viên khỏi hệ thống
- 🔍 **Tìm kiếm**: Tìm kiếm nhân viên theo từ khóa
- 🎯 **Lọc dữ liệu**: Lọc theo phòng ban, trạng thái
- 📊 **Thống kê**: Xem báo cáo thống kê nhân viên
- 🔢 **Tự động sinh mã**: Tự động tạo mã nhân viên

## 📋 Yêu cầu hệ thống

- Python 3.8 trở lên
- MongoDB 4.0 trở lên
- Tkinter (thường đi kèm với Python)

## 🚀 Cài đặt

### 1. Cài đặt MongoDB

**Windows:**
- Tải MongoDB Community Server từ: https://www.mongodb.com/try/download/community
- Cài đặt và khởi động MongoDB service

**Hoặc sử dụng Docker:**
```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

### 2. Cài đặt Python dependencies

```bash
cd e:\QLNV
pip install -r requirements.txt
```

### 3. Chạy ứng dụng

```bash
python main.py
```

## 📁 Cấu trúc thư mục

```
QLNV/
├── config.py              # Cấu hình ứng dụng
├── main.py                # File chính để chạy ứng dụng
├── requirements.txt       # Dependencies
├── README.md              # Hướng dẫn sử dụng
├── database/
│   ├── __init__.py
│   └── connection.py      # Kết nối MongoDB
├── models/
│   ├── __init__.py
│   └── employee.py        # Model nhân viên
├── services/
│   ├── __init__.py
│   └── employee_service.py # Logic xử lý nghiệp vụ
└── gui/
    ├── __init__.py
    └── main_window.py     # Giao diện chính
```

## 🔧 Cấu hình

Chỉnh sửa file `config.py` để thay đổi cấu hình kết nối MongoDB:

```python
MONGODB_CONFIG = {
    "host": "localhost",
    "port": 27017,
    "database": "employee_management",
    "collection": "employees"
}
```

## 📖 Hướng dẫn sử dụng

### Thêm nhân viên mới
1. Click nút "➕ Thêm mới"
2. Điền thông tin vào form bên phải
3. Click nút "💾 Lưu"

### Sửa thông tin nhân viên
1. Click chọn nhân viên trong danh sách
2. Thông tin sẽ hiển thị bên phải
3. Chỉnh sửa và click "💾 Lưu"

### Xóa nhân viên
1. Click chọn nhân viên cần xóa
2. Click nút "🗑️ Xóa"
3. Xác nhận xóa

### Tìm kiếm
- Nhập từ khóa vào ô tìm kiếm
- Nhấn Enter hoặc click "🔍 Tìm kiếm"

### Lọc dữ liệu
- Chọn phòng ban hoặc trạng thái từ dropdown
- Danh sách sẽ tự động cập nhật

## 📊 Thông tin nhân viên

Mỗi nhân viên bao gồm các thông tin:
- Mã nhân viên (tự động sinh)
- Họ và tên
- Ngày sinh
- Giới tính
- Địa chỉ
- Số điện thoại
- Email
- Phòng ban
- Chức vụ
- Lương
- Ngày vào làm
- Trạng thái

## 🛠️ Phát triển

### Thêm phòng ban mới
Chỉnh sửa danh sách `PHONG_BAN` trong file `models/employee.py`

### Thêm chức vụ mới
Chỉnh sửa danh sách `CHUC_VU` trong file `models/employee.py`

## 📝 License

MIT License - Tự do sử dụng và phát triển.

## 👨‍💻 Tác giả

Ứng dụng được tạo bởi GitHub Copilot.
