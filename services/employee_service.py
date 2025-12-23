"""
Service xử lý nghiệp vụ nhân viên
"""
from datetime import datetime
from bson import ObjectId
from typing import List, Optional, Dict
from database.connection import db_connection
from models.employee import Employee


class EmployeeService:
    """Service quản lý nhân viên"""
    
    def __init__(self):
        self.collection = db_connection.get_collection()
    
    def create_employee(self, employee: Employee) -> Optional[str]:
        """Thêm nhân viên mới"""
        try:
            # Kiểm tra mã nhân viên đã tồn tại chưa
            if self.get_by_ma_nv(employee.ma_nv):
                return None
            
            result = self.collection.insert_one(employee.to_dict())
            return str(result.inserted_id)
        except Exception as e:
            print(f"Lỗi khi thêm nhân viên: {e}")
            return None
    
    def get_all_employees(self) -> List[Employee]:
        """Lấy tất cả nhân viên"""
        try:
            employees = []
            for doc in self.collection.find().sort("ngay_tao", -1):
                employees.append(Employee.from_dict(doc))
            return employees
        except Exception as e:
            print(f"Lỗi khi lấy danh sách nhân viên: {e}")
            return []
    
    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        """Lấy nhân viên theo ID"""
        try:
            doc = self.collection.find_one({"_id": ObjectId(employee_id)})
            if doc:
                return Employee.from_dict(doc)
            return None
        except Exception as e:
            print(f"Lỗi khi lấy nhân viên: {e}")
            return None
    
    def get_by_ma_nv(self, ma_nv: str) -> Optional[Employee]:
        """Lấy nhân viên theo mã nhân viên"""
        try:
            doc = self.collection.find_one({"ma_nv": ma_nv})
            if doc:
                return Employee.from_dict(doc)
            return None
        except Exception as e:
            print(f"Lỗi khi lấy nhân viên: {e}")
            return None
    
    def update_employee(self, employee_id: str, update_data: Dict) -> bool:
        """Cập nhật thông tin nhân viên"""
        try:
            update_data["ngay_cap_nhat"] = datetime.now()
            result = self.collection.update_one(
                {"_id": ObjectId(employee_id)},
                {"$set": update_data}
            )
            return result.modified_count > 0
        except Exception as e:
            print(f"Lỗi khi cập nhật nhân viên: {e}")
            return False
    
    def delete_employee(self, employee_id: str) -> bool:
        """Xóa nhân viên"""
        try:
            result = self.collection.delete_one({"_id": ObjectId(employee_id)})
            return result.deleted_count > 0
        except Exception as e:
            print(f"Lỗi khi xóa nhân viên: {e}")
            return False
    
    def search_employees(self, keyword: str) -> List[Employee]:
        """Tìm kiếm nhân viên theo từ khóa"""
        try:
            query = {
                "$or": [
                    {"ma_nv": {"$regex": keyword, "$options": "i"}},
                    {"ho_ten": {"$regex": keyword, "$options": "i"}},
                    {"email": {"$regex": keyword, "$options": "i"}},
                    {"so_dien_thoai": {"$regex": keyword, "$options": "i"}},
                    {"phong_ban": {"$regex": keyword, "$options": "i"}}
                ]
            }
            employees = []
            for doc in self.collection.find(query):
                employees.append(Employee.from_dict(doc))
            return employees
        except Exception as e:
            print(f"Lỗi khi tìm kiếm: {e}")
            return []
    
    def filter_by_department(self, phong_ban: str) -> List[Employee]:
        """Lọc nhân viên theo phòng ban"""
        try:
            employees = []
            for doc in self.collection.find({"phong_ban": phong_ban}):
                employees.append(Employee.from_dict(doc))
            return employees
        except Exception as e:
            print(f"Lỗi khi lọc: {e}")
            return []
    
    def filter_by_status(self, trang_thai: str) -> List[Employee]:
        """Lọc nhân viên theo trạng thái"""
        try:
            employees = []
            for doc in self.collection.find({"trang_thai": trang_thai}):
                employees.append(Employee.from_dict(doc))
            return employees
        except Exception as e:
            print(f"Lỗi khi lọc: {e}")
            return []
    
    def get_statistics(self) -> Dict:
        """Thống kê nhân viên"""
        try:
            total = self.collection.count_documents({})
            active = self.collection.count_documents({"trang_thai": "Đang làm việc"})
            on_leave = self.collection.count_documents({"trang_thai": "Nghỉ phép"})
            resigned = self.collection.count_documents({"trang_thai": "Đã nghỉ việc"})
            probation = self.collection.count_documents({"trang_thai": "Thử việc"})
            
            # Thống kê theo phòng ban
            dept_stats = list(self.collection.aggregate([
                {"$group": {"_id": "$phong_ban", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}}
            ]))
            
            # Tổng lương
            salary_stats = list(self.collection.aggregate([
                {"$group": {
                    "_id": None,
                    "total_salary": {"$sum": "$luong"},
                    "avg_salary": {"$avg": "$luong"},
                    "max_salary": {"$max": "$luong"},
                    "min_salary": {"$min": "$luong"}
                }}
            ]))
            
            return {
                "total": total,
                "active": active,
                "on_leave": on_leave,
                "resigned": resigned,
                "probation": probation,
                "by_department": dept_stats,
                "salary": salary_stats[0] if salary_stats else {}
            }
        except Exception as e:
            print(f"Lỗi khi thống kê: {e}")
            return {}
    
    def generate_employee_id(self) -> str:
        """Tự động sinh mã nhân viên"""
        try:
            # Lấy mã nhân viên lớn nhất
            last_emp = self.collection.find_one(
                {"ma_nv": {"$regex": "^NV"}},
                sort=[("ma_nv", -1)]
            )
            if last_emp:
                last_num = int(last_emp["ma_nv"][2:])
                new_num = last_num + 1
            else:
                new_num = 1
            return f"NV{new_num:04d}"
        except Exception as e:
            print(f"Lỗi khi sinh mã: {e}")
            return f"NV{datetime.now().strftime('%H%M%S')}"
