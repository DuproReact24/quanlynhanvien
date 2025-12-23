"""
Model Nhân viên
"""
from datetime import datetime
from bson import ObjectId


class Employee:
    """Class đại diện cho một nhân viên"""
    
    def __init__(self, 
                 ma_nv: str,
                 ho_ten: str,
                 ngay_sinh: str,
                 gioi_tinh: str,
                 dia_chi: str,
                 so_dien_thoai: str,
                 email: str,
                 phong_ban: str,
                 chuc_vu: str,
                 luong: float,
                 ngay_vao_lam: str,
                 trang_thai: str = "Đang làm việc",
                 _id: ObjectId = None):
        
        self._id = _id
        self.ma_nv = ma_nv
        self.ho_ten = ho_ten
        self.ngay_sinh = ngay_sinh
        self.gioi_tinh = gioi_tinh
        self.dia_chi = dia_chi
        self.so_dien_thoai = so_dien_thoai
        self.email = email
        self.phong_ban = phong_ban
        self.chuc_vu = chuc_vu
        self.luong = luong
        self.ngay_vao_lam = ngay_vao_lam
        self.trang_thai = trang_thai
        self.ngay_tao = datetime.now()
        self.ngay_cap_nhat = datetime.now()
    
    def to_dict(self) -> dict:
        """Chuyển đổi thành dictionary để lưu vào MongoDB"""
        data = {
            "ma_nv": self.ma_nv,
            "ho_ten": self.ho_ten,
            "ngay_sinh": self.ngay_sinh,
            "gioi_tinh": self.gioi_tinh,
            "dia_chi": self.dia_chi,
            "so_dien_thoai": self.so_dien_thoai,
            "email": self.email,
            "phong_ban": self.phong_ban,
            "chuc_vu": self.chuc_vu,
            "luong": self.luong,
            "ngay_vao_lam": self.ngay_vao_lam,
            "trang_thai": self.trang_thai,
            "ngay_tao": self.ngay_tao,
            "ngay_cap_nhat": self.ngay_cap_nhat
        }
        if self._id:
            data["_id"] = self._id
        return data
    
    @staticmethod
    def from_dict(data: dict) -> 'Employee':
        """Tạo Employee từ dictionary"""
        emp = Employee(
            ma_nv=data.get("ma_nv", ""),
            ho_ten=data.get("ho_ten", ""),
            ngay_sinh=data.get("ngay_sinh", ""),
            gioi_tinh=data.get("gioi_tinh", ""),
            dia_chi=data.get("dia_chi", ""),
            so_dien_thoai=data.get("so_dien_thoai", ""),
            email=data.get("email", ""),
            phong_ban=data.get("phong_ban", ""),
            chuc_vu=data.get("chuc_vu", ""),
            luong=data.get("luong", 0),
            ngay_vao_lam=data.get("ngay_vao_lam", ""),
            trang_thai=data.get("trang_thai", "Đang làm việc"),
            _id=data.get("_id")
        )
        emp.ngay_tao = data.get("ngay_tao", datetime.now())
        emp.ngay_cap_nhat = data.get("ngay_cap_nhat", datetime.now())
        return emp
    
    def __str__(self):
        return f"Employee({self.ma_nv}, {self.ho_ten}, {self.phong_ban})"


# Danh sách phòng ban
PHONG_BAN = [
    "Phòng Nhân sự",
    "Phòng Kế toán",
    "Phòng IT",
    "Phòng Kinh doanh",
    "Phòng Marketing",
    "Phòng Hành chính",
    "Phòng R&D",
    "Phòng Sản xuất"
]

# Danh sách chức vụ
CHUC_VU = [
    "Nhân viên",
    "Trưởng nhóm",
    "Phó phòng",
    "Trưởng phòng",
    "Phó giám đốc",
    "Giám đốc"
]

# Danh sách trạng thái
TRANG_THAI = [
    "Đang làm việc",
    "Nghỉ phép",
    "Đã nghỉ việc",
    "Thử việc"
]
