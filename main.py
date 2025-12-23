"""
Ứng dụng Quản lý Nhân viên
Sử dụng Python + MongoDB + Tkinter
"""
import tkinter as tk
from tkinter import messagebox
import sys

# Thêm thư mục gốc vào path
sys.path.insert(0, '.')

from database.connection import db_connection
from gui.main_window import MainWindow


def main():
    """Hàm chính khởi chạy ứng dụng"""
    print("=" * 50)
    print("   HỆ THỐNG QUẢN LÝ NHÂN VIÊN")
    print("   Version 1.0.0")
    print("=" * 50)
    
    # Kết nối MongoDB
    print("\n[*] Đang kết nối MongoDB...")
    if not db_connection.connect():
        print("[!] Không thể kết nối MongoDB!")
        print("[!] Vui lòng kiểm tra:")
        print("    1. MongoDB đã được cài đặt và đang chạy")
        print("    2. Cấu hình kết nối trong config.py")
        
        # Hỏi người dùng có muốn tiếp tục không
        root = tk.Tk()
        root.withdraw()
        if not messagebox.askyesno(
            "Lỗi kết nối",
            "Không thể kết nối MongoDB!\n\n"
            "Vui lòng đảm bảo MongoDB đang chạy.\n\n"
            "Bạn có muốn thử lại không?"
        ):
            sys.exit(1)
        root.destroy()
        
        # Thử kết nối lại
        if not db_connection.connect():
            messagebox.showerror("Lỗi", "Vẫn không thể kết nối MongoDB!")
            sys.exit(1)
    
    # Khởi tạo giao diện
    print("[*] Đang khởi tạo giao diện...")
    root = tk.Tk()
    
    # Icon cho ứng dụng (nếu có)
    try:
        root.iconbitmap('icon.ico')
    except:
        pass
    
    # Khởi tạo cửa sổ chính
    app = MainWindow(root)
    
    # Xử lý khi đóng ứng dụng
    def on_closing():
        if messagebox.askokcancel("Thoát", "Bạn có muốn thoát ứng dụng?"):
            db_connection.close()
            root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    print("[*] Ứng dụng đã sẵn sàng!")
    print("[*] Đang mở giao diện...")
    
    # Chạy ứng dụng
    root.mainloop()


if __name__ == "__main__":
    main()
