"""
Script kiểm tra dữ liệu trong MongoDB
"""
from pymongo import MongoClient
from datetime import datetime

def check_database():
    print("=" * 50)
    print("   KIỂM TRA DỮ LIỆU MONGODB")
    print("=" * 50)
    
    try:
        # Kết nối MongoDB
        client = MongoClient('localhost', 27017, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')
        print("\n✓ Kết nối MongoDB thành công!")
        
        # Lấy database và collection
        db = client['employee_management']
        collection = db['employees']
        
        # Đếm số nhân viên
        total = collection.count_documents({})
        print(f"\n📊 Tổng số nhân viên: {total}")
        
        if total > 0:
            print("\n" + "-" * 50)
            print("DANH SÁCH NHÂN VIÊN:")
            print("-" * 50)
            
            for i, doc in enumerate(collection.find(), 1):
                print(f"\n[{i}] {doc.get('ma_nv', 'N/A')} - {doc.get('ho_ten', 'N/A')}")
                print(f"    📧 Email: {doc.get('email', 'N/A')}")
                print(f"    📞 SĐT: {doc.get('so_dien_thoai', 'N/A')}")
                print(f"    🏢 Phòng ban: {doc.get('phong_ban', 'N/A')}")
                print(f"    💼 Chức vụ: {doc.get('chuc_vu', 'N/A')}")
                print(f"    💰 Lương: {doc.get('luong', 0):,.0f} VNĐ")
                print(f"    📋 Trạng thái: {doc.get('trang_thai', 'N/A')}")
        else:
            print("\n⚠️ Chưa có nhân viên nào trong database!")
            print("   Hãy thêm nhân viên qua ứng dụng.")
        
        client.close()
        
    except Exception as e:
        print(f"\n✗ Lỗi: {e}")
        print("\n⚠️ Đảm bảo MongoDB đang chạy!")

if __name__ == "__main__":
    check_database()
