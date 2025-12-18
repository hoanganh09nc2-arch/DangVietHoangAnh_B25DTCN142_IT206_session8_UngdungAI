# -*- coding: utf-8 -*-
"""
╔══════════════════════════════════════════════════════════════════════╗
║              CHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN - STUDENT MANAGER        ║
║              Tác giả: [Tên của bạn]                                  ║
║              Ngày: 18/12/2025                                        ║
╚══════════════════════════════════════════════════════════════════════╝

LUỒNG CHẠY CHƯƠNG TRÌNH:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. KHỞI ĐỘNG:
   - Khởi tạo danh sách sinh viên rỗng hoặc có dữ liệu mặc định
   - Hiển thị menu chính

2. MENU CHÍNH (vòng lặp):
   - Hiển thị 9 chức năng
   - Người dùng chọn số (0-8)
   - Thực hiện chức năng tương ứng
   - Quay lại menu (trừ khi chọn 0 - Thoát)

3. CÁC CHỨC NĂNG:
   [1] Nhập sinh viên      → Thêm 1 SV thủ công
   [2] In danh sách        → Hiển thị tất cả SV
   [3] Ghi file            → Lưu vào file .txt
   [4] Đọc file            → Load từ file .txt
   [5] Tìm kiếm            → Tìm theo tên/ID
   [6] Sắp xếp             → Sắp xếp theo điểm TB
   [7] Thêm sinh viên      → Thêm SV (kiểm tra trùng ID)
   [8] Xóa sinh viên       → Xóa theo ID
   [9] Tạo dữ liệu test    → Sinh 10 SV giả lập

4. THOÁT:
   - Chọn [0] để thoát chương trình
   - Hỏi có muốn lưu dữ liệu không
"""

import os
import random

# ╔═══════════════════════════════════════════════════════════════════╗
# ║                     PHẦN 1: BIẾN TOÀN CỤC                         ║
# ╚═══════════════════════════════════════════════════════════════════╝

# Danh sách lưu trữ tất cả sinh viên trong bộ nhớ
danh_sach_sinh_vien = []

# Tên file mặc định để lưu/đọc dữ liệu
TEN_FILE_MAC_DINH = "sinh_vien.txt"


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 2: HÀM TIỆN ÍCH (UTILITY FUNCTIONS)            ║
# ╚═══════════════════════════════════════════════════════════════════╝

def xoa_man_hinh():
    """
    Xóa màn hình console để giao diện gọn gàng hơn
    Hỗ trợ cả Windows (cls) và Linux/Mac (clear)
    """
    os.system('cls' if os.name == 'nt' else 'clear')


def nhan_enter_de_tiep_tuc():
    """
    Dừng màn hình và đợi người dùng nhấn Enter
    Giúp người dùng có thời gian đọc kết quả trước khi quay về menu
    """
    input("\n⏸  Nhấn Enter để tiếp tục...")


def tinh_diem_trung_binh(diem_toan, diem_ly, diem_hoa):
    """
    Tính điểm trung bình của 3 môn
    
    Tham số:
        diem_toan (float): Điểm môn Toán
        diem_ly (float): Điểm môn Lý
        diem_hoa (float): Điểm môn Hóa
    
    Trả về:
        float: Điểm trung bình, làm tròn 2 chữ số thập phân
    """
    return round((diem_toan + diem_ly + diem_hoa) / 3, 2)


def xep_loai_sinh_vien(diem_tb):
    """
    Xếp loại học lực dựa trên điểm trung bình
    
    Tham số:
        diem_tb (float): Điểm trung bình
    
    Trả về:
        str: Xếp loại (Xuất sắc, Giỏi, Khá, Trung bình, Yếu)
    """
    if diem_tb >= 9.0:
        return "Xuất sắc"
    elif diem_tb >= 8.0:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"


# ╔═══════════════════════════════════════════════════════════════════╗
# ║         PHẦN 3: HÀM KIỂM TRA VÀ VALIDATE DỮ LIỆU                 ║
# ╚═══════════════════════════════════════════════════════════════════╝

def kiem_tra_id_ton_tai(student_id):
    """
    Kiểm tra ID sinh viên đã tồn tại trong danh sách chưa
    
    Tham số:
        student_id (str): ID sinh viên cần kiểm tra
    
    Trả về:
        bool: True nếu ID đã tồn tại, False nếu chưa
    
    Chức năng:
        - Duyệt qua toàn bộ danh sách sinh viên
        - So sánh ID (không phân biệt hoa thường)
    """
    for sv in danh_sach_sinh_vien:
        if sv['id'].lower() == student_id.lower():
            return True
    return False


def tim_sinh_vien_theo_id(student_id):
    """
    Tìm sinh viên trong danh sách theo ID
    
    Tham số:
        student_id (str): ID sinh viên cần tìm
    
    Trả về:
        dict: Dictionary chứa thông tin sinh viên nếu tìm thấy
        None: Nếu không tìm thấy
    """
    for sv in danh_sach_sinh_vien:
        if sv['id'].lower() == student_id.lower():
            return sv
    return None


def validate_diem(diem_str, ten_mon):
    """
    Kiểm tra và chuyển đổi điểm số từ string sang float
    
    Tham số:
        diem_str (str): Chuỗi điểm số người dùng nhập
        ten_mon (str): Tên môn học (để hiển thị lỗi)
    
    Trả về:
        float: Điểm số hợp lệ (0-10)
        None: Nếu không hợp lệ
    """
    try:
        diem = float(diem_str)
        if 0 <= diem <= 10:
            return diem
        else:
            print(f"❌ Lỗi: Điểm {ten_mon} phải từ 0 đến 10!")
            return None
    except ValueError:
        print(f"❌ Lỗi: Điểm {ten_mon} phải là số!")
        return None


# ╔═══════════════════════════════════════════════════════════════════╗
# ║           PHẦN 4: CHỨC NĂNG 1 - NHẬP SINH VIÊN                   ║
# ╚═══════════════════════════════════════════════════════════════════╝

def nhap_sinh_vien():
    """
    CHỨC NĂNG 1: Nhập thông tin sinh viên mới từ bàn phím
    
    Luồng xử lý:
        1. Nhập ID sinh viên
        2. Nhập họ tên
        3. Nhập điểm 3 môn (Toán, Lý, Hóa)
        4. Tự động tính điểm TB và xếp loại
        5. Thêm vào danh sách sinh viên
    
    Không kiểm tra trùng ID (khác với chức năng 7)
    """
    print("\n" + "="*70)
    print("📝 NHẬP THÔNG TIN SINH VIÊN MỚI")
    print("="*70)
    
    # Bước 1: Nhập ID sinh viên
    student_id = input("👤 Nhập ID sinh viên (VD: SV001): ").strip()
    if not student_id:
        print("❌ ID không được để trống!")
        return
    
    # Bước 2: Nhập họ tên
    ho_ten = input("📛 Nhập họ tên: ").strip()
    if not ho_ten:
        print("❌ Họ tên không được để trống!")
        return
    
    # Bước 3: Nhập điểm Toán (có validate)
    diem_toan = None
    while diem_toan is None:
        diem_str = input("📊 Nhập điểm Toán (0-10): ").strip()
        diem_toan = validate_diem(diem_str, "Toán")
    
    # Bước 4: Nhập điểm Lý (có validate)
    diem_ly = None
    while diem_ly is None:
        diem_str = input("📊 Nhập điểm Lý (0-10): ").strip()
        diem_ly = validate_diem(diem_str, "Lý")
    
    # Bước 5: Nhập điểm Hóa (có validate)
    diem_hoa = None
    while diem_hoa is None:
        diem_str = input("📊 Nhập điểm Hóa (0-10): ").strip()
        diem_hoa = validate_diem(diem_str, "Hóa")
    
    # Bước 6: Tính điểm trung bình và xếp loại
    diem_tb = tinh_diem_trung_binh(diem_toan, diem_ly, diem_hoa)
    xep_loai = xep_loai_sinh_vien(diem_tb)
    
    # Bước 7: Tạo dictionary cho sinh viên
    sinh_vien_moi = {
        'id': student_id,
        'ho_ten': ho_ten,
        'diem_toan': diem_toan,
        'diem_ly': diem_ly,
        'diem_hoa': diem_hoa,
        'diem_tb': diem_tb,
        'xep_loai': xep_loai
    }
    
    # Bước 8: Thêm vào danh sách toàn cục
    danh_sach_sinh_vien.append(sinh_vien_moi)
    
    # Thông báo thành công
    print("\n✅ ĐÃ THÊM SINH VIÊN THÀNH CÔNG!")
    print(f"   ID: {student_id} - Họ tên: {ho_ten}")
    print(f"   Điểm TB: {diem_tb} - Xếp loại: {xep_loai}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║            PHẦN 5: CHỨC NĂNG 2 - IN DANH SÁCH                    ║
# ╚═══════════════════════════════════════════════════════════════════╝

def in_danh_sach():
    """
    CHỨC NĂNG 2: Hiển thị danh sách tất cả sinh viên
    
    Luồng xử lý:
        1. Kiểm tra danh sách có rỗng không
        2. In tiêu đề bảng
        3. Duyệt và in từng sinh viên
        4. Hiển thị tổng số sinh viên
    
    Format: Bảng đẹp với cột ID, Họ tên, Toán, Lý, Hóa, ĐTB, Xếp loại
    """
    print("\n" + "="*100)
    print("📋 DANH SÁCH SINH VIÊN")
    print("="*100)
    
    # Kiểm tra danh sách rỗng
    if len(danh_sach_sinh_vien) == 0:
        print("⚠️  Danh sách trống! Chưa có sinh viên nào.")
        return
    
    # In tiêu đề bảng với format đẹp
    print(f"{'STT':<5} {'ID':<10} {'Họ tên':<25} {'Toán':<7} {'Lý':<7} {'Hóa':<7} {'ĐTB':<7} {'Xếp loại':<15}")
    print("-"*100)
    
    # Duyệt và in từng sinh viên
    for i, sv in enumerate(danh_sach_sinh_vien, 1):
        print(f"{i:<5} {sv['id']:<10} {sv['ho_ten']:<25} "
              f"{sv['diem_toan']:<7} {sv['diem_ly']:<7} {sv['diem_hoa']:<7} "
              f"{sv['diem_tb']:<7} {sv['xep_loai']:<15}")
    
    # Hiển thị tổng số
    print("="*100)
    print(f"📊 Tổng số sinh viên: {len(danh_sach_sinh_vien)}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 6: CHỨC NĂNG 3 - GHI FILE                      ║
# ╚═══════════════════════════════════════════════════════════════════╝

def ghi_file():
    """
    CHỨC NĂNG 3: Lưu danh sách sinh viên vào file
    
    Luồng xử lý:
        1. Nhập tên file (hoặc dùng mặc định)
        2. Mở file với chế độ ghi (overwrite)
        3. Ghi số lượng sinh viên
        4. Ghi thông tin từng sinh viên (format: ID|Tên|Toán|Lý|Hóa)
        5. Đóng file và thông báo
    
    Format file:
        Dòng 1: Số lượng sinh viên
        Các dòng tiếp: ID|Họ tên|Toán|Lý|Hóa
    """
    print("\n" + "="*70)
    print("💾 GHI DỮ LIỆU VÀO FILE")
    print("="*70)
    
    # Kiểm tra danh sách rỗng
    if len(danh_sach_sinh_vien) == 0:
        print("⚠️  Danh sách trống! Không có dữ liệu để ghi.")
        return
    
    # Nhập tên file
    ten_file = input(f"📁 Nhập tên file (Enter = '{TEN_FILE_MAC_DINH}'): ").strip()
    if not ten_file:
        ten_file = TEN_FILE_MAC_DINH
    
    try:
        # Mở file với chế độ ghi (encoding UTF-8 cho tiếng Việt)
        with open(ten_file, 'w', encoding='utf-8') as f:
            # Ghi dòng đầu tiên: số lượng sinh viên
            f.write(f"{len(danh_sach_sinh_vien)}\n")
            
            # Ghi thông tin từng sinh viên
            for sv in danh_sach_sinh_vien:
                # Format: ID|Họ tên|Điểm Toán|Điểm Lý|Điểm Hóa
                dong = f"{sv['id']}|{sv['ho_ten']}|{sv['diem_toan']}|{sv['diem_ly']}|{sv['diem_hoa']}\n"
                f.write(dong)
        
        # Thông báo thành công
        print(f"\n✅ ĐÃ GHI {len(danh_sach_sinh_vien)} SINH VIÊN VÀO FILE: {ten_file}")
        
    except Exception as e:
        print(f"❌ Lỗi khi ghi file: {e}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 7: CHỨC NĂNG 4 - ĐỌC FILE                      ║
# ╚═══════════════════════════════════════════════════════════════════╝

def doc_file():
    """
    CHỨC NĂNG 4: Đọc dữ liệu sinh viên từ file
    
    Luồng xử lý:
        1. Nhập tên file cần đọc
        2. Kiểm tra file có tồn tại không
        3. Đọc dòng đầu: số lượng sinh viên
        4. Đọc từng dòng và parse dữ liệu (split theo |)
        5. Tính điểm TB và xếp loại
        6. Thêm vào danh sách toàn cục
    
    Lưu ý: Dữ liệu hiện tại sẽ bị XÓA và thay thế bằng dữ liệu từ file
    """
    global danh_sach_sinh_vien
    
    print("\n" + "="*70)
    print("📂 ĐỌC DỮ LIỆU TỪ FILE")
    print("="*70)
    
    # Nhập tên file
    ten_file = input(f"📁 Nhập tên file (Enter = '{TEN_FILE_MAC_DINH}'): ").strip()
    if not ten_file:
        ten_file = TEN_FILE_MAC_DINH
    
    # Kiểm tra file có tồn tại không
    if not os.path.exists(ten_file):
        print(f"❌ Lỗi: File '{ten_file}' không tồn tại!")
        return
    
    try:
        # Mở file với chế độ đọc
        with open(ten_file, 'r', encoding='utf-8') as f:
            # Đọc dòng đầu: số lượng sinh viên
            so_luong = int(f.readline().strip())
            
            # Xóa danh sách hiện tại
            danh_sach_sinh_vien = []
            
            # Đọc thông tin từng sinh viên
            for i in range(so_luong):
                dong = f.readline().strip()
                
                # Parse dữ liệu (split theo |)
                du_lieu = dong.split('|')
                
                if len(du_lieu) >= 5:
                    # Lấy thông tin
                    student_id = du_lieu[0]
                    ho_ten = du_lieu[1]
                    diem_toan = float(du_lieu[2])
                    diem_ly = float(du_lieu[3])
                    diem_hoa = float(du_lieu[4])
                    
                    # Tính điểm TB và xếp loại
                    diem_tb = tinh_diem_trung_binh(diem_toan, diem_ly, diem_hoa)
                    xep_loai = xep_loai_sinh_vien(diem_tb)
                    
                    # Tạo dictionary và thêm vào danh sách
                    sinh_vien = {
                        'id': student_id,
                        'ho_ten': ho_ten,
                        'diem_toan': diem_toan,
                        'diem_ly': diem_ly,
                        'diem_hoa': diem_hoa,
                        'diem_tb': diem_tb,
                        'xep_loai': xep_loai
                    }
                    danh_sach_sinh_vien.append(sinh_vien)
        
        # Thông báo thành công
        print(f"\n✅ ĐÃ ĐỌC {len(danh_sach_sinh_vien)} SINH VIÊN TỪ FILE: {ten_file}")
        
    except Exception as e:
        print(f"❌ Lỗi khi đọc file: {e}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 8: CHỨC NĂNG 5 - TÌM KIẾM                      ║
# ╚═══════════════════════════════════════════════════════════════════╝

def tim_kiem():
    """
    CHỨC NĂNG 5: Tìm kiếm sinh viên theo tên hoặc ID
    
    Luồng xử lý:
        1. Chọn loại tìm kiếm (theo ID hoặc tên)
        2. Nhập từ khóa tìm kiếm
        3. Duyệt danh sách và tìm sinh viên phù hợp
        4. Hiển thị kết quả
    
    Tìm kiếm không phân biệt hoa thường (case-insensitive)
    Tìm theo tên: hỗ trợ tìm kiếm một phần (substring)
    """
    print("\n" + "="*70)
    print("🔍 TÌM KIẾM SINH VIÊN")
    print("="*70)
    
    # Kiểm tra danh sách rỗng
    if len(danh_sach_sinh_vien) == 0:
        print("⚠️  Danh sách trống! Không có sinh viên để tìm kiếm.")
        return
    
    # Menu con: chọn loại tìm kiếm
    print("\n1. Tìm theo ID")
    print("2. Tìm theo tên")
    lua_chon = input("\n👉 Chọn loại tìm kiếm (1-2): ").strip()
    
    ket_qua = []
    
    if lua_chon == '1':
        # Tìm theo ID (chính xác)
        keyword = input("🔎 Nhập ID cần tìm: ").strip()
        
        for sv in danh_sach_sinh_vien:
            if sv['id'].lower() == keyword.lower():
                ket_qua.append(sv)
    
    elif lua_chon == '2':
        # Tìm theo tên (substring, không phân biệt hoa thường)
        keyword = input("🔎 Nhập tên cần tìm: ").strip()
        
        for sv in danh_sach_sinh_vien:
            if keyword.lower() in sv['ho_ten'].lower():
                ket_qua.append(sv)
    
    else:
        print("❌ Lựa chọn không hợp lệ!")
        return
    
    # Hiển thị kết quả
    if len(ket_qua) == 0:
        print(f"\n❌ Không tìm thấy sinh viên nào!")
    else:
        print(f"\n✅ Tìm thấy {len(ket_qua)} sinh viên:")
        print("="*100)
        print(f"{'ID':<10} {'Họ tên':<25} {'Toán':<7} {'Lý':<7} {'Hóa':<7} {'ĐTB':<7} {'Xếp loại':<15}")
        print("-"*100)
        
        for sv in ket_qua:
            print(f"{sv['id']:<10} {sv['ho_ten']:<25} "
                  f"{sv['diem_toan']:<7} {sv['diem_ly']:<7} {sv['diem_hoa']:<7} "
                  f"{sv['diem_tb']:<7} {sv['xep_loai']:<15}")
        
        print("="*100)


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 9: CHỨC NĂNG 6 - SẮP XẾP                       ║
# ╚═══════════════════════════════════════════════════════════════════╝

def sap_xep():
    """
    CHỨC NĂNG 6: Sắp xếp danh sách sinh viên theo điểm TB
    
    Luồng xử lý:
        1. Chọn thứ tự sắp xếp (tăng dần hoặc giảm dần)
        2. Sử dụng hàm sort() với key=điểm TB
        3. Hiển thị danh sách đã sắp xếp
    
    Sử dụng: sorted() hoặc list.sort() với lambda function
    """
    print("\n" + "="*70)
    print("📊 SẮP XẾP SINH VIÊN THEO ĐIỂM TRUNG BÌNH")
    print("="*70)
    
    # Kiểm tra danh sách rỗng
    if len(danh_sach_sinh_vien) == 0:
        print("⚠️  Danh sách trống! Không có sinh viên để sắp xếp.")
        return
    
    # Menu con: chọn thứ tự sắp xếp
    print("\n1. Sắp xếp tăng dần (điểm thấp → cao)")
    print("2. Sắp xếp giảm dần (điểm cao → thấp)")
    lua_chon = input("\n👉 Chọn thứ tự (1-2): ").strip()
    
    if lua_chon == '1':
        # Sắp xếp tăng dần (reverse=False)
        danh_sach_sinh_vien.sort(key=lambda sv: sv['diem_tb'], reverse=False)
        print("\n✅ Đã sắp xếp tăng dần theo điểm TB!")
    
    elif lua_chon == '2':
        # Sắp xếp giảm dần (reverse=True)
        danh_sach_sinh_vien.sort(key=lambda sv: sv['diem_tb'], reverse=True)
        print("\n✅ Đã sắp xếp giảm dần theo điểm TB!")
    
    else:
        print("❌ Lựa chọn không hợp lệ!")
        return
    
    # Hiển thị danh sách đã sắp xếp
    in_danh_sach()


# ╔═══════════════════════════════════════════════════════════════════╗
# ║          PHẦN 10: CHỨC NĂNG 7 - THÊM SINH VIÊN (CÓ CHECK)       ║
# ╚═══════════════════════════════════════════════════════════════════╝

def them_sinh_vien():
    """
    CHỨC NĂNG 7: Thêm sinh viên mới (CÓ KIỂM TRA TRÙNG ID)
    
    Luồng xử lý:
        1. Nhập ID sinh viên
        2. KIỂM TRA ID đã tồn tại chưa → Nếu trùng: BÁO LỖI
        3. Nhập họ tên và điểm
        4. Tính điểm TB và xếp loại
        5. Thêm vào danh sách
    
    Khác với chức năng 1: Có thêm bước kiểm tra trùng ID
    """
    print("\n" + "="*70)
    print("➕ THÊM SINH VIÊN MỚI (KIỂM TRA TRÙNG ID)")
    print("="*70)
    
    # Bước 1: Nhập ID
    student_id = input("👤 Nhập ID sinh viên (VD: SV001): ").strip()
    if not student_id:
        print("❌ ID không được để trống!")
        return
    
    # Bước 2: KIỂM TRA TRÙNG ID (TEST CASE)
    if kiem_tra_id_ton_tai(student_id):
        print(f"\n❌ LỖI: ID '{student_id}' ĐÃ TỒN TẠI!")
        
        # Hiển thị thông tin sinh viên hiện tại
        sv_cu = tim_sinh_vien_theo_id(student_id)
        if sv_cu:
            print(f"   Sinh viên hiện tại: {sv_cu['ho_ten']}")
            print(f"   Điểm TB: {sv_cu['diem_tb']}")
        
        print("   ➡️  Vui lòng chọn ID khác!")
        return
    
    # Bước 3-8: Giống chức năng nhap_sinh_vien()
    ho_ten = input("📛 Nhập họ tên: ").strip()
    if not ho_ten:
        print("❌ Họ tên không được để trống!")
        return
    
    diem_toan = None
    while diem_toan is None:
        diem_str = input("📊 Nhập điểm Toán (0-10): ").strip()
        diem_toan = validate_diem(diem_str, "Toán")
    
    diem_ly = None
    while diem_ly is None:
        diem_str = input("📊 Nhập điểm Lý (0-10): ").strip()
        diem_ly = validate_diem(diem_str, "Lý")
    
    diem_hoa = None
    while diem_hoa is None:
        diem_str = input("📊 Nhập điểm Hóa (0-10): ").strip()
        diem_hoa = validate_diem(diem_str, "Hóa")
    
    diem_tb = tinh_diem_trung_binh(diem_toan, diem_ly, diem_hoa)
    xep_loai = xep_loai_sinh_vien(diem_tb)
    
    sinh_vien_moi = {
        'id': student_id,
        'ho_ten': ho_ten,
        'diem_toan': diem_toan,
        'diem_ly': diem_ly,
        'diem_hoa': diem_hoa,
        'diem_tb': diem_tb,
        'xep_loai': xep_loai
    }
    
    danh_sach_sinh_vien.append(sinh_vien_moi)
    
    print("\n✅ ĐÃ THÊM SINH VIÊN THÀNH CÔNG!")
    print(f"   ID: {student_id} - Họ tên: {ho_ten}")
    print(f"   Điểm TB: {diem_tb} - Xếp loại: {xep_loai}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║              PHẦN 11: CHỨC NĂNG 8 - XÓA SINH VIÊN                ║
# ╚═══════════════════════════════════════════════════════════════════╝

def xoa_sinh_vien():
    """
    CHỨC NĂNG 8: Xóa sinh viên theo ID
    
    Luồng xử lý:
        1. Hiển thị danh sách sinh viên hiện tại
        2. Nhập ID sinh viên cần xóa
        3. KIỂM TRA ID có tồn tại không → Nếu không: BÁO LỖI
        4. Hiển thị thông tin sinh viên sẽ bị xóa
        5. Xác nhận xóa
        6. Xóa khỏi danh sách
    """
    print("\n" + "="*70)
    print("🗑️  XÓA SINH VIÊN")
    print("="*70)
    
    # Kiểm tra danh sách rỗng
    if len(danh_sach_sinh_vien) == 0:
        print("⚠️  Danh sách trống! Không có sinh viên để xóa.")
        return
    
    # Hiển thị danh sách hiện tại
    print("\nDanh sách sinh viên hiện tại:")
    print(f"{'STT':<5} {'ID':<10} {'Họ tên':<25}")
    print("-"*45)
    for i, sv in enumerate(danh_sach_sinh_vien, 1):
        print(f"{i:<5} {sv['id']:<10} {sv['ho_ten']:<25}")
    print("="*45)
    
    # Nhập ID cần xóa
    student_id = input("\n🔎 Nhập ID sinh viên cần xóa: ").strip()
    
    # KIỂM TRA ID CÓ TỒN TẠI KHÔNG (TEST CASE)
    sv_can_xoa = tim_sinh_vien_theo_id(student_id)
    
    if sv_can_xoa is None:
        print(f"\n❌ LỖI: Không tìm thấy sinh viên có ID '{student_id}'!")
        print("   ➡️  Vui lòng kiểm tra lại ID trong danh sách")
        return
    
    # Hiển thị thông tin sinh viên sẽ bị xóa
    print("\n⚠️  Thông tin sinh viên sẽ bị xóa:")
    print(f"   ID: {sv_can_xoa['id']}")
    print(f"   Họ tên: {sv_can_xoa['ho_ten']}")
    print(f"   Điểm TB: {sv_can_xoa['diem_tb']}")
    print(f"   Xếp loại: {sv_can_xoa['xep_loai']}")
    
    # Xác nhận xóa
    xac_nhan = input("\n❓ Bạn có chắc chắn muốn xóa? (yes/no): ").strip().lower()
    
    if xac_nhan in ['yes', 'y', 'có', 'co']:
        # Xóa sinh viên khỏi danh sách
        danh_sach_sinh_vien.remove(sv_can_xoa)
        
        print(f"\n✅ ĐÃ XÓA SINH VIÊN '{sv_can_xoa['ho_ten']}' (ID: {student_id}) THÀNH CÔNG!")
        print(f"   Số sinh viên còn lại: {len(danh_sach_sinh_vien)}")
    else:
        print("\n⚠️  Đã hủy thao tác xóa")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║        PHẦN 12: CHỨC NĂNG 9 - TẠO DỮ LIỆU TEST (10 SV)          ║
# ╚═══════════════════════════════════════════════════════════════════╝

def tao_du_lieu_test():
    """
    CHỨC NĂNG 9: Tạo 10 sinh viên giả lập để test
    
    Luồng xử lý:
        1. Tạo danh sách 10 sinh viên với dữ liệu random
        2. ID: SV001 - SV010
        3. Tên: Chọn ngẫu nhiên từ danh sách tên Việt Nam
        4. Điểm: Random từ 0-10
        5. Thêm vào danh sách toàn cục
    
    Dữ liệu mẫu:
        - Họ: Nguyễn, Trần, Lê, Phạm, Hoàng, Vũ, Đỗ, Bùi, Mai, Đinh
        - Tên đệm: Văn, Thị, Đức, Hữu, Quốc
        - Tên: An, Bình, Chi, Dũng, Hoa, Khoa, Lan, Mai, Nam, Oanh
    """
    global danh_sach_sinh_vien
    
    print("\n" + "="*70)
    print("🎲 TẠO DỮ LIỆU TEST - 10 SINH VIÊN GIẢ LẬP")
    print("="*70)
    
    # Hỏi có muốn xóa dữ liệu cũ không
    if len(danh_sach_sinh_vien) > 0:
        xac_nhan = input(f"\n⚠️  Danh sách hiện có {len(danh_sach_sinh_vien)} sinh viên. Xóa hết? (yes/no): ").strip().lower()
        if xac_nhan in ['yes', 'y', 'có', 'co']:
            danh_sach_sinh_vien = []
            print("✅ Đã xóa dữ liệu cũ!")
    
    # Danh sách tên tiếng Việt để random
    ho_dem = ['Nguyễn Văn', 'Trần Thị', 'Lê Văn', 'Phạm Thị', 'Hoàng Đức', 
              'Vũ Thị', 'Đỗ Văn', 'Bùi Quốc', 'Mai Thị', 'Đinh Hữu']
    
    ten = ['An', 'Bình', 'Chi', 'Dũng', 'Em', 'Hoa', 'Khoa', 'Lan', 'Mai', 'Nam',
           'Oanh', 'Phong', 'Quỳnh', 'Sơn', 'Tâm', 'Uy', 'Vân', 'Xuân', 'Yến', 'Zũng']
    
    print("\n⏳ Đang tạo 10 sinh viên...")
    
    # Tạo 10 sinh viên
    for i in range(1, 11):
        # Tạo ID: SV001, SV002, ..., SV010
        student_id = f"SV{i:03d}"
        
        # Random họ tên
        ho_ten = f"{random.choice(ho_dem)} {random.choice(ten)}"
        
        # Random điểm (làm tròn 1 chữ số)
        diem_toan = round(random.uniform(0, 10), 1)
        diem_ly = round(random.uniform(0, 10), 1)
        diem_hoa = round(random.uniform(0, 10), 1)
        
        # Tính điểm TB và xếp loại
        diem_tb = tinh_diem_trung_binh(diem_toan, diem_ly, diem_hoa)
        xep_loai = xep_loai_sinh_vien(diem_tb)
        
        # Tạo sinh viên
        sinh_vien = {
            'id': student_id,
            'ho_ten': ho_ten,
            'diem_toan': diem_toan,
            'diem_ly': diem_ly,
            'diem_hoa': diem_hoa,
            'diem_tb': diem_tb,
            'xep_loai': xep_loai
        }
        
        # Thêm vào danh sách
        danh_sach_sinh_vien.append(sinh_vien)
        
        # Hiển thị tiến trình
        print(f"   [{i}/10] Đã tạo: {student_id} - {ho_ten} (ĐTB: {diem_tb})")
    
    print("\n✅ ĐÃ TẠO XONG 10 SINH VIÊN GIẢ LẬP!")
    print(f"   Tổng số sinh viên trong danh sách: {len(danh_sach_sinh_vien)}")


# ╔═══════════════════════════════════════════════════════════════════╗
# ║                  PHẦN 13: HIỂN THỊ MENU CHÍNH                    ║
# ╚═══════════════════════════════════════════════════════════════════╝

def hien_thi_menu():
    """
    Hiển thị menu chính của chương trình
    
    Menu gồm 9 chức năng chính + 1 thoát
    Được gọi mỗi khi quay về vòng lặp chính
    """
    print("\n" + "="*60)
    print(" "*15 + "📚 STUDENT MANAGER 📚")
    print("="*60)
    print(" [1] 📝 Nhập sinh viên")
    print(" [2] 📋 In danh sách")
    print(" [3] 💾 Ghi file")
    print(" [4] 📂 Đọc file")
    print(" [5] 🔍 Tìm kiếm")
    print(" [6] 📊 Sắp xếp")
    print(" [7] ➕ Thêm sinh viên (kiểm tra trùng ID)")
    print(" [8] 🗑️  Xóa sinh viên")
    print(" [9] 🎲 Tạo 10 sinh viên test")
    print(" [0] 🚪 Thoát")
    print("="*60)


# ╔═══════════════════════════════════════════════════════════════════╗
# ║                PHẦN 14: HÀM MAIN - VÒNG LẶP CHÍNH                ║
# ╚═══════════════════════════════════════════════════════════════════╝

def main():
    """
    Hàm main - Điểm khởi đầu của chương trình
    
    LUỒNG CHẠY CHÍNH:
        1. Hiển thị tiêu đề chương trình
        2. Vòng lặp vô hạn (while True):
           - Hiển thị menu
           - Nhận lựa chọn từ người dùng
           - Gọi hàm tương ứng
           - Dừng màn hình (nhấn Enter)
           - Quay lại menu
        3. Thoát khi người dùng chọn 0
    
    Xử lý:
        - Try-except để bắt lỗi nhập sai
        - Xóa màn hình giữa các lần chọn (tùy chọn)
        - Dừng màn hình sau mỗi chức năng
    """
    # Tiêu đề chương trình
    print("\n" + "╔" + "="*68 + "╗")
    print("║" + " "*12 + "CHÀO MỪNG ĐẾN VỚI STUDENT MANAGER" + " "*22 + "║")
    print("║" + " "*16 + "Chương trình quản lý sinh viên" + " "*23 + "║")
    print("╚" + "="*68 + "╝")
    
    # Vòng lặp chính của chương trình
    while True:
        # Hiển thị menu
        hien_thi_menu()
        
        # Nhận lựa chọn từ người dùng
        lua_chon = input("\n👉 Chọn chức năng (0-9): ").strip()
        
        # Xử lý theo lựa chọn
        if lua_chon == '1':
            # Chức năng 1: Nhập sinh viên
            nhap_sinh_vien()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '2':
            # Chức năng 2: In danh sách
            in_danh_sach()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '3':
            # Chức năng 3: Ghi file
            ghi_file()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '4':
            # Chức năng 4: Đọc file
            doc_file()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '5':
            # Chức năng 5: Tìm kiếm
            tim_kiem()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '6':
            # Chức năng 6: Sắp xếp
            sap_xep()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '7':
            # Chức năng 7: Thêm sinh viên (có check trùng ID)
            them_sinh_vien()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '8':
            # Chức năng 8: Xóa sinh viên
            xoa_sinh_vien()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '9':
            # Chức năng 9: Tạo 10 sinh viên test
            tao_du_lieu_test()
            nhan_enter_de_tiep_tuc()
        
        elif lua_chon == '0':
            # Thoát chương trình
            print("\n" + "="*60)
            
            # Hỏi có muốn lưu dữ liệu trước khi thoát không
            if len(danh_sach_sinh_vien) > 0:
                luu = input("💾 Bạn có muốn lưu dữ liệu trước khi thoát? (yes/no): ").strip().lower()
                if luu in ['yes', 'y', 'có', 'co']:
                    ghi_file()
            
            print("\n👋 CẢM ƠN BẠN ĐÃ SỬ DỤNG CHƯƠNG TRÌNH!")
            print("=" * 60)
            break
        
        else:
            # Lựa chọn không hợp lệ
            print("\n❌ Lựa chọn không hợp lệ! Vui lòng chọn từ 0-9.")
            nhan_enter_de_tiep_tuc()


# ╔═══════════════════════════════════════════════════════════════════╗
# ║                     KHỞI CHẠY CHƯƠNG TRÌNH                       ║
# ╚═══════════════════════════════════════════════════════════════════╝

if __name__ == "__main__":
    main()
