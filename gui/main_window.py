"""
Giao diện chính của ứng dụng
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from config import APP_CONFIG
from services.employee_service import EmployeeService
from models.employee import Employee, PHONG_BAN, CHUC_VU, TRANG_THAI


class MainWindow:
    """Cửa sổ chính của ứng dụng"""
    
    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_CONFIG['title']} v{APP_CONFIG['version']}")
        self.root.geometry(APP_CONFIG['window_size'])
        self.root.minsize(1000, 600)
        
        # Service
        self.service = EmployeeService()
        
        # Biến lưu ID nhân viên đang chọn
        self.selected_id = None
        
        # Tạo giao diện
        self.create_styles()
        self.create_widgets()
        self.load_employees()
    
    def create_styles(self):
        """Tạo styles cho giao diện"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Style cho các nút
        style.configure('Primary.TButton', 
                       padding=10, 
                       font=('Segoe UI', 10))
        style.configure('Success.TButton', 
                       padding=10, 
                       font=('Segoe UI', 10))
        style.configure('Danger.TButton', 
                       padding=10, 
                       font=('Segoe UI', 10))
        
        # Style cho labels
        style.configure('Header.TLabel', 
                       font=('Segoe UI', 16, 'bold'))
        style.configure('SubHeader.TLabel', 
                       font=('Segoe UI', 12, 'bold'))
        
        # Style cho Treeview
        style.configure('Treeview', 
                       font=('Segoe UI', 10),
                       rowheight=28)
        style.configure('Treeview.Heading', 
                       font=('Segoe UI', 10, 'bold'))
    
    def create_widgets(self):
        """Tạo các widget"""
        # Frame chính
        main_frame = ttk.Frame(self.root, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Tiêu đề
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(title_frame, 
                 text="🏢 HỆ THỐNG QUẢN LÝ NHÂN VIÊN",
                 style='Header.TLabel').pack(side=tk.LEFT)
        
        # Frame tìm kiếm
        search_frame = ttk.LabelFrame(main_frame, text="Tìm kiếm", padding=10)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="Từ khóa:").pack(side=tk.LEFT, padx=(0, 5))
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, 
                                      textvariable=self.search_var, 
                                      width=30)
        self.search_entry.pack(side=tk.LEFT, padx=(0, 10))
        self.search_entry.bind('<Return>', lambda e: self.search_employees())
        
        ttk.Button(search_frame, 
                  text="🔍 Tìm kiếm",
                  command=self.search_employees).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(search_frame, 
                  text="🔄 Làm mới",
                  command=self.load_employees).pack(side=tk.LEFT, padx=(0, 10))
        
        # Filter theo phòng ban
        ttk.Label(search_frame, text="Phòng ban:").pack(side=tk.LEFT, padx=(20, 5))
        self.filter_dept_var = tk.StringVar(value="Tất cả")
        dept_combo = ttk.Combobox(search_frame, 
                                  textvariable=self.filter_dept_var,
                                  values=["Tất cả"] + PHONG_BAN,
                                  state='readonly',
                                  width=20)
        dept_combo.pack(side=tk.LEFT, padx=(0, 5))
        dept_combo.bind('<<ComboboxSelected>>', lambda e: self.filter_employees())
        
        # Filter theo trạng thái
        ttk.Label(search_frame, text="Trạng thái:").pack(side=tk.LEFT, padx=(10, 5))
        self.filter_status_var = tk.StringVar(value="Tất cả")
        status_combo = ttk.Combobox(search_frame,
                                    textvariable=self.filter_status_var,
                                    values=["Tất cả"] + TRANG_THAI,
                                    state='readonly',
                                    width=15)
        status_combo.pack(side=tk.LEFT)
        status_combo.bind('<<ComboboxSelected>>', lambda e: self.filter_employees())
        
        # Thống kê
        ttk.Button(search_frame,
                  text="📊 Thống kê",
                  command=self.show_statistics).pack(side=tk.RIGHT)
        
        # Paned window để chia màn hình
        paned = ttk.PanedWindow(main_frame, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)
        
        # Frame bên trái - Danh sách nhân viên
        left_frame = ttk.Frame(paned)
        paned.add(left_frame, weight=3)
        
        # Treeview
        tree_frame = ttk.Frame(left_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        y_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        x_scroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview columns
        columns = ('ma_nv', 'ho_ten', 'phong_ban', 'chuc_vu', 'so_dien_thoai', 'trang_thai')
        self.tree = ttk.Treeview(tree_frame,
                                 columns=columns,
                                 show='headings',
                                 yscrollcommand=y_scroll.set,
                                 xscrollcommand=x_scroll.set)
        
        y_scroll.config(command=self.tree.yview)
        x_scroll.config(command=self.tree.xview)
        
        # Định nghĩa columns
        self.tree.heading('ma_nv', text='Mã NV')
        self.tree.heading('ho_ten', text='Họ tên')
        self.tree.heading('phong_ban', text='Phòng ban')
        self.tree.heading('chuc_vu', text='Chức vụ')
        self.tree.heading('so_dien_thoai', text='Số điện thoại')
        self.tree.heading('trang_thai', text='Trạng thái')
        
        self.tree.column('ma_nv', width=80, minwidth=80)
        self.tree.column('ho_ten', width=150, minwidth=120)
        self.tree.column('phong_ban', width=130, minwidth=100)
        self.tree.column('chuc_vu', width=100, minwidth=80)
        self.tree.column('so_dien_thoai', width=110, minwidth=100)
        self.tree.column('trang_thai', width=100, minwidth=80)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        self.tree.bind('<Double-1>', lambda e: self.edit_employee())
        
        # Buttons frame
        btn_frame = ttk.Frame(left_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        ttk.Button(btn_frame, 
                  text="➕ Thêm mới",
                  style='Primary.TButton',
                  command=self.add_employee).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(btn_frame,
                  text="✏️ Sửa",
                  style='Success.TButton',
                  command=self.edit_employee).pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(btn_frame,
                  text="🗑️ Xóa",
                  style='Danger.TButton',
                  command=self.delete_employee).pack(side=tk.LEFT)
        
        # Label hiển thị số lượng
        self.count_label = ttk.Label(btn_frame, text="Tổng: 0 nhân viên")
        self.count_label.pack(side=tk.RIGHT)
        
        # Frame bên phải - Chi tiết nhân viên
        right_frame = ttk.LabelFrame(paned, text="Chi tiết nhân viên", padding=10)
        paned.add(right_frame, weight=2)
        
        self.create_detail_form(right_frame)
    
    def create_detail_form(self, parent):
        """Tạo form chi tiết nhân viên"""
        # Mã NV
        row = 0
        ttk.Label(parent, text="Mã nhân viên:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.ma_nv_var = tk.StringVar()
        self.ma_nv_entry = ttk.Entry(parent, textvariable=self.ma_nv_var, width=25)
        self.ma_nv_entry.grid(row=row, column=1, sticky=tk.W, pady=5)
        ttk.Button(parent, text="Tự động", width=8,
                  command=self.auto_generate_id).grid(row=row, column=2, padx=5)
        
        # Họ tên
        row += 1
        ttk.Label(parent, text="Họ và tên: *").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.ho_ten_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.ho_ten_var, width=35).grid(
            row=row, column=1, columnspan=2, sticky=tk.W, pady=5)
        
        # Ngày sinh
        row += 1
        ttk.Label(parent, text="Ngày sinh:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.ngay_sinh_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.ngay_sinh_var, width=20).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        ttk.Label(parent, text="(dd/mm/yyyy)").grid(row=row, column=2, sticky=tk.W)
        
        # Giới tính
        row += 1
        ttk.Label(parent, text="Giới tính:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.gioi_tinh_var = tk.StringVar(value="Nam")
        gender_frame = ttk.Frame(parent)
        gender_frame.grid(row=row, column=1, sticky=tk.W, pady=5)
        ttk.Radiobutton(gender_frame, text="Nam", variable=self.gioi_tinh_var, 
                       value="Nam").pack(side=tk.LEFT)
        ttk.Radiobutton(gender_frame, text="Nữ", variable=self.gioi_tinh_var,
                       value="Nữ").pack(side=tk.LEFT, padx=10)
        
        # Địa chỉ
        row += 1
        ttk.Label(parent, text="Địa chỉ:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.dia_chi_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.dia_chi_var, width=35).grid(
            row=row, column=1, columnspan=2, sticky=tk.W, pady=5)
        
        # Số điện thoại
        row += 1
        ttk.Label(parent, text="Số điện thoại: *").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.sdt_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.sdt_var, width=20).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        
        # Email
        row += 1
        ttk.Label(parent, text="Email:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.email_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.email_var, width=35).grid(
            row=row, column=1, columnspan=2, sticky=tk.W, pady=5)
        
        # Phòng ban
        row += 1
        ttk.Label(parent, text="Phòng ban: *").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.phong_ban_var = tk.StringVar()
        ttk.Combobox(parent, textvariable=self.phong_ban_var,
                    values=PHONG_BAN, state='readonly', width=22).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        
        # Chức vụ
        row += 1
        ttk.Label(parent, text="Chức vụ: *").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.chuc_vu_var = tk.StringVar()
        ttk.Combobox(parent, textvariable=self.chuc_vu_var,
                    values=CHUC_VU, state='readonly', width=22).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        
        # Lương
        row += 1
        ttk.Label(parent, text="Lương: *").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.luong_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.luong_var, width=20).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        ttk.Label(parent, text="VNĐ").grid(row=row, column=2, sticky=tk.W)
        
        # Ngày vào làm
        row += 1
        ttk.Label(parent, text="Ngày vào làm:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.ngay_vao_lam_var = tk.StringVar()
        ttk.Entry(parent, textvariable=self.ngay_vao_lam_var, width=20).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        
        # Trạng thái
        row += 1
        ttk.Label(parent, text="Trạng thái:").grid(row=row, column=0, sticky=tk.W, pady=5)
        self.trang_thai_var = tk.StringVar(value="Đang làm việc")
        ttk.Combobox(parent, textvariable=self.trang_thai_var,
                    values=TRANG_THAI, state='readonly', width=22).grid(
            row=row, column=1, sticky=tk.W, pady=5)
        
        # Buttons
        row += 1
        btn_frame = ttk.Frame(parent)
        btn_frame.grid(row=row, column=0, columnspan=3, pady=20)
        
        ttk.Button(btn_frame, text="💾 Lưu", width=12,
                  command=self.save_employee).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🔄 Làm mới form", width=12,
                  command=self.clear_form).pack(side=tk.LEFT, padx=5)
    
    def load_employees(self):
        """Tải danh sách nhân viên"""
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Reset filter
        self.filter_dept_var.set("Tất cả")
        self.filter_status_var.set("Tất cả")
        self.search_var.set("")
        
        # Tải dữ liệu mới
        employees = self.service.get_all_employees()
        for emp in employees:
            self.tree.insert('', tk.END, iid=str(emp._id), values=(
                emp.ma_nv,
                emp.ho_ten,
                emp.phong_ban,
                emp.chuc_vu,
                emp.so_dien_thoai,
                emp.trang_thai
            ))
        
        self.count_label.config(text=f"Tổng: {len(employees)} nhân viên")
        self.clear_form()
    
    def on_select(self, event):
        """Xử lý khi chọn nhân viên trong danh sách"""
        selection = self.tree.selection()
        if selection:
            self.selected_id = selection[0]
            employee = self.service.get_by_id(self.selected_id)
            if employee:
                self.fill_form(employee)
    
    def fill_form(self, employee: Employee):
        """Điền dữ liệu vào form"""
        self.ma_nv_var.set(employee.ma_nv)
        self.ho_ten_var.set(employee.ho_ten)
        self.ngay_sinh_var.set(employee.ngay_sinh)
        self.gioi_tinh_var.set(employee.gioi_tinh)
        self.dia_chi_var.set(employee.dia_chi)
        self.sdt_var.set(employee.so_dien_thoai)
        self.email_var.set(employee.email)
        self.phong_ban_var.set(employee.phong_ban)
        self.chuc_vu_var.set(employee.chuc_vu)
        self.luong_var.set(str(employee.luong))
        self.ngay_vao_lam_var.set(employee.ngay_vao_lam)
        self.trang_thai_var.set(employee.trang_thai)
    
    def clear_form(self):
        """Xóa dữ liệu trong form"""
        self.selected_id = None
        self.ma_nv_var.set("")
        self.ho_ten_var.set("")
        self.ngay_sinh_var.set("")
        self.gioi_tinh_var.set("Nam")
        self.dia_chi_var.set("")
        self.sdt_var.set("")
        self.email_var.set("")
        self.phong_ban_var.set("")
        self.chuc_vu_var.set("")
        self.luong_var.set("")
        self.ngay_vao_lam_var.set("")
        self.trang_thai_var.set("Đang làm việc")
        
        # Bỏ chọn trong treeview
        for item in self.tree.selection():
            self.tree.selection_remove(item)
    
    def validate_form(self) -> bool:
        """Kiểm tra dữ liệu form"""
        if not self.ma_nv_var.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập mã nhân viên!")
            return False
        if not self.ho_ten_var.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập họ tên!")
            return False
        if not self.sdt_var.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập số điện thoại!")
            return False
        if not self.phong_ban_var.get():
            messagebox.showerror("Lỗi", "Vui lòng chọn phòng ban!")
            return False
        if not self.chuc_vu_var.get():
            messagebox.showerror("Lỗi", "Vui lòng chọn chức vụ!")
            return False
        if not self.luong_var.get().strip():
            messagebox.showerror("Lỗi", "Vui lòng nhập lương!")
            return False
        
        try:
            float(self.luong_var.get().replace(",", ""))
        except ValueError:
            messagebox.showerror("Lỗi", "Lương phải là số!")
            return False
        
        return True
    
    def get_form_data(self) -> dict:
        """Lấy dữ liệu từ form"""
        return {
            "ma_nv": self.ma_nv_var.get().strip(),
            "ho_ten": self.ho_ten_var.get().strip(),
            "ngay_sinh": self.ngay_sinh_var.get().strip(),
            "gioi_tinh": self.gioi_tinh_var.get(),
            "dia_chi": self.dia_chi_var.get().strip(),
            "so_dien_thoai": self.sdt_var.get().strip(),
            "email": self.email_var.get().strip(),
            "phong_ban": self.phong_ban_var.get(),
            "chuc_vu": self.chuc_vu_var.get(),
            "luong": float(self.luong_var.get().replace(",", "")),
            "ngay_vao_lam": self.ngay_vao_lam_var.get().strip(),
            "trang_thai": self.trang_thai_var.get()
        }
    
    def auto_generate_id(self):
        """Tự động sinh mã nhân viên"""
        new_id = self.service.generate_employee_id()
        self.ma_nv_var.set(new_id)
    
    def add_employee(self):
        """Thêm nhân viên mới"""
        self.clear_form()
        self.auto_generate_id()
        self.ma_nv_entry.focus()
    
    def edit_employee(self):
        """Sửa nhân viên"""
        if not self.selected_id:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn nhân viên cần sửa!")
            return
    
    def save_employee(self):
        """Lưu nhân viên"""
        if not self.validate_form():
            return
        
        data = self.get_form_data()
        
        if self.selected_id:
            # Cập nhật
            if self.service.update_employee(self.selected_id, data):
                messagebox.showinfo("Thành công", "Cập nhật nhân viên thành công!")
                self.load_employees()
            else:
                messagebox.showerror("Lỗi", "Không thể cập nhật nhân viên!")
        else:
            # Thêm mới
            employee = Employee(**data)
            result = self.service.create_employee(employee)
            if result:
                messagebox.showinfo("Thành công", "Thêm nhân viên thành công!")
                self.load_employees()
            else:
                messagebox.showerror("Lỗi", "Mã nhân viên đã tồn tại hoặc có lỗi xảy ra!")
    
    def delete_employee(self):
        """Xóa nhân viên"""
        if not self.selected_id:
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn nhân viên cần xóa!")
            return
        
        if messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa nhân viên này?"):
            if self.service.delete_employee(self.selected_id):
                messagebox.showinfo("Thành công", "Xóa nhân viên thành công!")
                self.load_employees()
            else:
                messagebox.showerror("Lỗi", "Không thể xóa nhân viên!")
    
    def search_employees(self):
        """Tìm kiếm nhân viên"""
        keyword = self.search_var.get().strip()
        if not keyword:
            self.load_employees()
            return
        
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        employees = self.service.search_employees(keyword)
        for emp in employees:
            self.tree.insert('', tk.END, iid=str(emp._id), values=(
                emp.ma_nv,
                emp.ho_ten,
                emp.phong_ban,
                emp.chuc_vu,
                emp.so_dien_thoai,
                emp.trang_thai
            ))
        
        self.count_label.config(text=f"Tìm thấy: {len(employees)} nhân viên")
    
    def filter_employees(self):
        """Lọc nhân viên"""
        dept = self.filter_dept_var.get()
        status = self.filter_status_var.get()
        
        # Lấy tất cả nhân viên
        employees = self.service.get_all_employees()
        
        # Lọc theo phòng ban
        if dept != "Tất cả":
            employees = [e for e in employees if e.phong_ban == dept]
        
        # Lọc theo trạng thái
        if status != "Tất cả":
            employees = [e for e in employees if e.trang_thai == status]
        
        # Xóa dữ liệu cũ
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Hiển thị kết quả
        for emp in employees:
            self.tree.insert('', tk.END, iid=str(emp._id), values=(
                emp.ma_nv,
                emp.ho_ten,
                emp.phong_ban,
                emp.chuc_vu,
                emp.so_dien_thoai,
                emp.trang_thai
            ))
        
        self.count_label.config(text=f"Hiển thị: {len(employees)} nhân viên")
    
    def show_statistics(self):
        """Hiển thị thống kê"""
        stats = self.service.get_statistics()
        
        # Tạo cửa sổ thống kê
        stat_window = tk.Toplevel(self.root)
        stat_window.title("Thống kê nhân viên")
        stat_window.geometry("500x450")
        stat_window.resizable(False, False)
        
        # Frame chính
        main_frame = ttk.Frame(stat_window, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text="📊 THỐNG KÊ NHÂN VIÊN",
                 style='Header.TLabel').pack(pady=(0, 20))
        
        # Thống kê tổng quan
        overview_frame = ttk.LabelFrame(main_frame, text="Tổng quan", padding=10)
        overview_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(overview_frame, 
                 text=f"Tổng số nhân viên: {stats.get('total', 0)}",
                 font=('Segoe UI', 11)).pack(anchor=tk.W)
        ttk.Label(overview_frame,
                 text=f"  • Đang làm việc: {stats.get('active', 0)}").pack(anchor=tk.W)
        ttk.Label(overview_frame,
                 text=f"  • Nghỉ phép: {stats.get('on_leave', 0)}").pack(anchor=tk.W)
        ttk.Label(overview_frame,
                 text=f"  • Đã nghỉ việc: {stats.get('resigned', 0)}").pack(anchor=tk.W)
        ttk.Label(overview_frame,
                 text=f"  • Thử việc: {stats.get('probation', 0)}").pack(anchor=tk.W)
        
        # Thống kê lương
        salary_frame = ttk.LabelFrame(main_frame, text="Thống kê lương", padding=10)
        salary_frame.pack(fill=tk.X, pady=(0, 10))
        
        salary = stats.get('salary', {})
        if salary:
            ttk.Label(salary_frame,
                     text=f"Tổng lương: {salary.get('total_salary', 0):,.0f} VNĐ").pack(anchor=tk.W)
            ttk.Label(salary_frame,
                     text=f"Lương trung bình: {salary.get('avg_salary', 0):,.0f} VNĐ").pack(anchor=tk.W)
            ttk.Label(salary_frame,
                     text=f"Lương cao nhất: {salary.get('max_salary', 0):,.0f} VNĐ").pack(anchor=tk.W)
            ttk.Label(salary_frame,
                     text=f"Lương thấp nhất: {salary.get('min_salary', 0):,.0f} VNĐ").pack(anchor=tk.W)
        
        # Thống kê theo phòng ban
        dept_frame = ttk.LabelFrame(main_frame, text="Theo phòng ban", padding=10)
        dept_frame.pack(fill=tk.BOTH, expand=True)
        
        for dept in stats.get('by_department', []):
            ttk.Label(dept_frame,
                     text=f"  • {dept['_id']}: {dept['count']} người").pack(anchor=tk.W)
        
        ttk.Button(main_frame, text="Đóng",
                  command=stat_window.destroy).pack(pady=10)
