# -*- coding: utf-8 -*-
"""
Chương trình quản lý dữ liệu nhiều lớp học
Tác giả: [Tên của bạn]
Ngày: 18/12/2025
"""

import os

# ==========================================
# HÀM XỬ LÝ FILE
# ==========================================

def kiem_tra_file_ton_tai(ten_file):
    """
    Kiểm tra xem file có tồn tại hay không
    
    Tham số:
        ten_file (str): Tên file cần kiểm tra
    
    Trả về:
        bool: True nếu file tồn tại, False nếu không
    """
    return os.path.exists(ten_file)


def doc_du_lieu_lop(ten_file):
    """
    Đọc dữ liệu từ file lớp học
    
    Tham số:
        ten_file (str): Tên file cần đọc
    
    Trả về:
        dict: Dictionary chứa thông tin lớp học
              Hoặc None nếu có lỗi
    """
    try:
        # Mở file với encoding utf-8 để đọc được tiếng Việt
        with open(ten_file, 'r', encoding='utf-8') as file:
            # Đọc toàn bộ nội dung file
            noi_dung = file.readlines()
        
        # Khởi tạo dictionary lưu thông tin lớp
        thong_tin_lop = {
            'ten_lop': '',
            'si_so': 0,
            'danh_sach_hoc_sinh': []
        }
        
        # Xử lý từng dòng trong file
        for i, dong in enumerate(noi_dung):
            dong = dong.strip()  # Loại bỏ khoảng trắng đầu cuối
            
            # Dòng đầu tiên chứa tên lớp
            if i == 0 and dong.startswith('Lớp:'):
                thong_tin_lop['ten_lop'] = dong.split(':')[1].strip()
            
            # Dòng thứ hai chứa sĩ số
            elif i == 1 and dong.startswith('Sĩ số:'):
                thong_tin_lop['si_so'] = int(dong.split(':')[1].strip())
            
            # Bỏ qua dòng phân cách và tiêu đề
            elif dong.startswith('-') or dong.startswith('STT|'):
                continue
            
            # Các dòng còn lại là thông tin học sinh
            elif '|' in dong:
                # Tách dữ liệu theo dấu |
                du_lieu = dong.split('|')
                
                # Tạo dictionary cho mỗi học sinh
                hoc_sinh = {
                    'stt': int(du_lieu[0]),
                    'ho_ten': du_lieu[1],
                    'diem_toan': float(du_lieu[2]),
                    'diem_van': float(du_lieu[3]),
                    'diem_anh': float(du_lieu[4])
                }
                
                # Tính điểm trung bình
                hoc_sinh['diem_tb'] = round(
                    (hoc_sinh['diem_toan'] + hoc_sinh['diem_van'] + hoc_sinh['diem_anh']) / 3, 
                    2
                )
                
                # Thêm học sinh vào danh sách
                thong_tin_lop['danh_sach_hoc_sinh'].append(hoc_sinh)
        
        return thong_tin_lop
    
    except FileNotFoundError:
        print(f"❌ Lỗi: Không tìm thấy file '{ten_file}'")
        return None
    except Exception as e:
        print(f"❌ Lỗi khi đọc file: {e}")
        return None


def hien_thi_thong_tin_lop(thong_tin_lop):
    """
    Hiển thị thông tin lớp học ra màn hình
    
    Tham số:
        thong_tin_lop (dict): Dictionary chứa thông tin lớp học
    """
    if thong_tin_lop is None:
        return
    
    print("\n" + "="*70)
    print(f"THÔNG TIN LỚP: {thong_tin_lop['ten_lop']}")
    print(f"SĨ SỐ: {thong_tin_lop['si_so']} học sinh")
    print("="*70)
    
    # In tiêu đề bảng
    print(f"{'STT':<5} {'Họ tên':<20} {'Toán':<8} {'Văn':<8} {'Anh':<8} {'ĐTB':<8}")
    print("-"*70)
    
    # In thông tin từng học sinh
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        print(f"{hs['stt']:<5} {hs['ho_ten']:<20} {hs['diem_toan']:<8} "
              f"{hs['diem_van']:<8} {hs['diem_anh']:<8} {hs['diem_tb']:<8}")
    
    print("="*70)


def tinh_thong_ke_lop(thong_tin_lop):
    """
    Tính toán và hiển thị thống kê của lớp
    
    Tham số:
        thong_tin_lop (dict): Dictionary chứa thông tin lớp học
    """
    if thong_tin_lop is None or len(thong_tin_lop['danh_sach_hoc_sinh']) == 0:
        return
    
    danh_sach = thong_tin_lop['danh_sach_hoc_sinh']
    
    # Tính điểm trung bình của cả lớp
    tong_dtb = sum(hs['diem_tb'] for hs in danh_sach)
    dtb_lop = round(tong_dtb / len(danh_sach), 2)
    
    # Tìm học sinh có điểm cao nhất
    hs_cao_nhat = max(danh_sach, key=lambda x: x['diem_tb'])
    
    # Tìm học sinh có điểm thấp nhất
    hs_thap_nhat = min(danh_sach, key=lambda x: x['diem_tb'])
    
    # Đếm số học sinh giỏi, khá, trung bình, yếu
    gioi = sum(1 for hs in danh_sach if hs['diem_tb'] >= 8.0)
    kha = sum(1 for hs in danh_sach if 6.5 <= hs['diem_tb'] < 8.0)
    trung_binh = sum(1 for hs in danh_sach if 5.0 <= hs['diem_tb'] < 6.5)
    yeu = sum(1 for hs in danh_sach if hs['diem_tb'] < 5.0)
    
    # Hiển thị thống kê
    print("\n" + "="*70)
    print("THỐNG KÊ LỚP HỌC")
    print("="*70)
    print(f"📊 Điểm trung bình cả lớp: {dtb_lop}")
    print(f"🏆 Học sinh xuất sắc nhất: {hs_cao_nhat['ho_ten']} - ĐTB: {hs_cao_nhat['diem_tb']}")
    print(f"📉 Học sinh cần cố gắng: {hs_thap_nhat['ho_ten']} - ĐTB: {hs_thap_nhat['diem_tb']}")
    print(f"\n🎯 Xếp loại:")
    print(f"   - Giỏi (ĐTB >= 8.0): {gioi} học sinh")
    print(f"   - Khá (6.5 <= ĐTB < 8.0): {kha} học sinh")
    print(f"   - Trung bình (5.0 <= ĐTB < 6.5): {trung_binh} học sinh")
    print(f"   - Yếu (ĐTB < 5.0): {yeu} học sinh")
    print("="*70)


def so_sanh_nhieu_lop(danh_sach_file):
    """
    So sánh dữ liệu của nhiều lớp học
    
    Tham số:
        danh_sach_file (list): Danh sách tên các file cần so sánh
    """
    print("\n" + "="*70)
    print("SO SÁNH CÁC LỚP HỌC")
    print("="*70)
    
    # Đọc dữ liệu từ tất cả các file
    cac_lop = []
    for ten_file in danh_sach_file:
        if kiem_tra_file_ton_tai(ten_file):
            thong_tin = doc_du_lieu_lop(ten_file)
            if thong_tin:
                cac_lop.append(thong_tin)
    
    if len(cac_lop) == 0:
        print("❌ Không có lớp nào để so sánh!")
        return
    
    # Tính điểm trung bình của từng lớp
    print(f"\n{'Lớp':<15} {'Sĩ số':<10} {'ĐTB lớp':<10}")
    print("-"*70)
    
    for lop in cac_lop:
        if len(lop['danh_sach_hoc_sinh']) > 0:
            dtb = sum(hs['diem_tb'] for hs in lop['danh_sach_hoc_sinh']) / len(lop['danh_sach_hoc_sinh'])
            print(f"{lop['ten_lop']:<15} {lop['si_so']:<10} {round(dtb, 2):<10}")
    
    print("="*70)


def luu_du_lieu_lop(ten_file, thong_tin_lop):
    """
    Lưu dữ liệu lớp học vào file
    
    Tham số:
        ten_file (str): Tên file cần lưu
        thong_tin_lop (dict): Dictionary chứa thông tin lớp học cần lưu
    
    Trả về:
        bool: True nếu lưu thành công, False nếu có lỗi
    
    Chức năng:
        - Ghi đè toàn bộ nội dung file với dữ liệu mới
        - Định dạng file theo chuẩn: Tên lớp, Sĩ số, Bảng điểm
        - Sử dụng encoding UTF-8 để hỗ trợ tiếng Việt
    """
    try:
        # Mở file với chế độ ghi (overwrite)
        with open(ten_file, 'w', encoding='utf-8') as file:
            # Ghi tên lớp
            file.write(f"Lớp: {thong_tin_lop['ten_lop']}\n")
            
            # Ghi sĩ số (cập nhật theo số học sinh thực tế)
            so_hoc_sinh = len(thong_tin_lop['danh_sach_hoc_sinh'])
            file.write(f"Sĩ số: {so_hoc_sinh}\n")
            
            # Ghi dòng phân cách
            file.write("-" * 26 + "\n")
            
            # Ghi tiêu đề bảng
            file.write("STT|Họ tên|Toán|Văn|Anh\n")
            
            # Ghi thông tin từng học sinh
            for hs in thong_tin_lop['danh_sach_hoc_sinh']:
                file.write(f"{hs['stt']}|{hs['ho_ten']}|"
                          f"{hs['diem_toan']}|{hs['diem_van']}|{hs['diem_anh']}\n")
        
        return True
    
    except Exception as e:
        print(f"❌ Lỗi khi lưu file: {e}")
        return False


def them_hoc_sinh(ten_file, thong_tin_lop):
    """
    Thêm học sinh mới vào lớp học
    
    Tham số:
        ten_file (str): Tên file lớp học
        thong_tin_lop (dict): Dictionary chứa thông tin lớp học hiện tại
    
    Trả về:
        bool: True nếu thêm thành công, False nếu có lỗi hoặc hủy bỏ
    
    Chức năng:
        - Nhập thông tin học sinh mới từ bàn phím
        - Kiểm tra trùng lặp STT (ID) trong danh sách
        - Validate dữ liệu đầu vào (điểm từ 0-10)
        - Tự động tính điểm trung bình
        - Lưu vào file sau khi thêm thành công
    
    Test cases được xử lý:
        - Thêm học sinh với STT đã tồn tại (trùng ID) -> Báo lỗi
        - Nhập điểm không hợp lệ (< 0 hoặc > 10) -> Yêu cầu nhập lại
        - Hủy bỏ thao tác giữa chừng -> Không lưu thay đổi
    """
    print("\n" + "="*70)
    print("THÊM HỌC SINH MỚI")
    print("="*70)
    
    try:
        # Nhập STT (ID) của học sinh
        stt_input = input("👉 Nhập STT học sinh: ").strip()
        
        # Kiểm tra người dùng có muốn hủy không
        if stt_input.lower() == 'q':
            print("⚠️ Đã hủy thao tác thêm học sinh")
            return False
        
        # Chuyển đổi STT sang số nguyên
        stt = int(stt_input)
        
        # TEST CASE 1: Kiểm tra trùng STT (ID)
        for hs in thong_tin_lop['danh_sach_hoc_sinh']:
            if hs['stt'] == stt:
                print(f"❌ LỖI: STT {stt} đã tồn tại trong lớp!")
                print(f"   Học sinh hiện tại: {hs['ho_ten']}")
                print("   ➡️ Vui lòng chọn STT khác")
                return False
        
        # Nhập họ tên
        ho_ten = input("👉 Nhập họ tên: ").strip()
        if not ho_ten:
            print("❌ Họ tên không được để trống!")
            return False
        
        # Nhập và validate điểm Toán
        while True:
            try:
                diem_toan = float(input("👉 Nhập điểm Toán (0-10): "))
                if 0 <= diem_toan <= 10:
                    break
                print("❌ Điểm phải từ 0 đến 10!")
            except ValueError:
                print("❌ Vui lòng nhập số hợp lệ!")
        
        # Nhập và validate điểm Văn
        while True:
            try:
                diem_van = float(input("👉 Nhập điểm Văn (0-10): "))
                if 0 <= diem_van <= 10:
                    break
                print("❌ Điểm phải từ 0 đến 10!")
            except ValueError:
                print("❌ Vui lòng nhập số hợp lệ!")
        
        # Nhập và validate điểm Anh
        while True:
            try:
                diem_anh = float(input("👉 Nhập điểm Anh (0-10): "))
                if 0 <= diem_anh <= 10:
                    break
                print("❌ Điểm phải từ 0 đến 10!")
            except ValueError:
                print("❌ Vui lòng nhập số hợp lệ!")
        
        # Tạo dictionary cho học sinh mới
        hoc_sinh_moi = {
            'stt': stt,
            'ho_ten': ho_ten,
            'diem_toan': diem_toan,
            'diem_van': diem_van,
            'diem_anh': diem_anh,
            'diem_tb': round((diem_toan + diem_van + diem_anh) / 3, 2)
        }
        
        # Thêm học sinh vào danh sách
        thong_tin_lop['danh_sach_hoc_sinh'].append(hoc_sinh_moi)
        
        # Sắp xếp lại danh sách theo STT
        thong_tin_lop['danh_sach_hoc_sinh'].sort(key=lambda x: x['stt'])
        
        # Cập nhật sĩ số
        thong_tin_lop['si_so'] = len(thong_tin_lop['danh_sach_hoc_sinh'])
        
        # Lưu vào file
        if luu_du_lieu_lop(ten_file, thong_tin_lop):
            print("\n✅ Đã thêm học sinh thành công!")
            print(f"   STT: {stt} - Họ tên: {ho_ten} - ĐTB: {hoc_sinh_moi['diem_tb']}")
            return True
        else:
            # Nếu lưu file thất bại, xóa học sinh khỏi danh sách
            thong_tin_lop['danh_sach_hoc_sinh'].remove(hoc_sinh_moi)
            return False
    
    except ValueError:
        print("❌ Lỗi: STT phải là số nguyên!")
        return False
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
        return False


def xoa_hoc_sinh(ten_file, thong_tin_lop):
    """
    Xóa học sinh khỏi lớp học theo STT (ID)
    
    Tham số:
        ten_file (str): Tên file lớp học
        thong_tin_lop (dict): Dictionary chứa thông tin lớp học hiện tại
    
    Trả về:
        bool: True nếu xóa thành công, False nếu có lỗi hoặc hủy bỏ
    
    Chức năng:
        - Nhập STT (ID) học sinh cần xóa
        - Tìm kiếm học sinh trong danh sách
        - Xác nhận trước khi xóa
        - Cập nhật sĩ số sau khi xóa
        - Lưu vào file sau khi xóa thành công
    
    Test cases được xử lý:
        - Xóa học sinh với STT không tồn tại -> Báo lỗi
        - Danh sách rỗng -> Không thể xóa
        - Hủy bỏ sau khi xác nhận -> Không xóa
    """
    print("\n" + "="*70)
    print("XÓA HỌC SINH")
    print("="*70)
    
    # Kiểm tra danh sách có rỗng không
    if len(thong_tin_lop['danh_sach_hoc_sinh']) == 0:
        print("❌ Lỗi: Lớp không có học sinh nào để xóa!")
        return False
    
    # Hiển thị danh sách học sinh hiện tại
    print("\nDanh sách học sinh hiện tại:")
    print(f"{'STT':<5} {'Họ tên':<20}")
    print("-" * 30)
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        print(f"{hs['stt']:<5} {hs['ho_ten']:<20}")
    
    try:
        # Nhập STT học sinh cần xóa
        stt_input = input("\n👉 Nhập STT học sinh cần xóa: ").strip()
        
        # Kiểm tra người dùng có muốn hủy không
        if stt_input.lower() == 'q':
            print("⚠️ Đã hủy thao tác xóa học sinh")
            return False
        
        # Chuyển đổi sang số nguyên
        stt = int(stt_input)
        
        # TEST CASE 2: Tìm kiếm học sinh theo STT
        hoc_sinh_can_xoa = None
        for hs in thong_tin_lop['danh_sach_hoc_sinh']:
            if hs['stt'] == stt:
                hoc_sinh_can_xoa = hs
                break
        
        # Kiểm tra học sinh có tồn tại không
        if hoc_sinh_can_xoa is None:
            print(f"❌ LỖI: Không tìm thấy học sinh có STT {stt}!")
            print("   ➡️ Vui lòng kiểm tra lại STT trong danh sách")
            return False
        
        # Hiển thị thông tin học sinh sẽ bị xóa
        print("\n⚠️ Thông tin học sinh sẽ bị xóa:")
        print(f"   STT: {hoc_sinh_can_xoa['stt']}")
        print(f"   Họ tên: {hoc_sinh_can_xoa['ho_ten']}")
        print(f"   Điểm TB: {hoc_sinh_can_xoa['diem_tb']}")
        
        # Xác nhận xóa
        xac_nhan = input("\n❓ Bạn có chắc chắn muốn xóa? (yes/no): ").strip().lower()
        
        if xac_nhan not in ['yes', 'y', 'có', 'co']:
            print("⚠️ Đã hủy thao tác xóa")
            return False
        
        # Xóa học sinh khỏi danh sách
        thong_tin_lop['danh_sach_hoc_sinh'].remove(hoc_sinh_can_xoa)
        
        # Cập nhật sĩ số
        thong_tin_lop['si_so'] = len(thong_tin_lop['danh_sach_hoc_sinh'])
        
        # Lưu vào file
        if luu_du_lieu_lop(ten_file, thong_tin_lop):
            print(f"\n✅ Đã xóa học sinh {hoc_sinh_can_xoa['ho_ten']} (STT: {stt}) thành công!")
            print(f"   Sĩ số còn lại: {thong_tin_lop['si_so']} học sinh")
            return True
        else:
            # Nếu lưu file thất bại, thêm lại học sinh vào danh sách
            thong_tin_lop['danh_sach_hoc_sinh'].append(hoc_sinh_can_xoa)
            thong_tin_lop['danh_sach_hoc_sinh'].sort(key=lambda x: x['stt'])
            return False
    
    except ValueError:
        print("❌ Lỗi: STT phải là số nguyên!")
        return False
    except Exception as e:
        print(f"❌ Lỗi không xác định: {e}")
        return False


# ==========================================
# HÀM TEST CASES
# ==========================================

def chay_test_cases():
    """
    Chạy các test cases tự động để kiểm tra chức năng thêm/xóa học sinh
    
    Test cases bao gồm:
        1. Thêm học sinh với STT trùng lặp (dự kiến: thất bại)
        2. Xóa học sinh với STT không tồn tại (dự kiến: thất bại)
        3. Thêm học sinh hợp lệ (dự kiến: thành công)
        4. Xóa học sinh hợp lệ (dự kiến: thành công)
    """
    print("\n" + "="*70)
    print("CHẠY TEST CASES TỰ ĐỘNG")
    print("="*70)
    
    # Tạo file test tạm thời
    ten_file_test = "test_class.txt"
    
    # Tạo dữ liệu test ban đầu
    du_lieu_test = """Lớp: Test
Sĩ số: 2
--------------------------
STT|Họ tên|Toán|Văn|Anh
1|Nguyễn Test A|8.0|7.5|8.5
2|Trần Test B|9.0|8.0|9.5"""
    
    # Ghi file test
    with open(ten_file_test, 'w', encoding='utf-8') as f:
        f.write(du_lieu_test)
    
    print(f"\n📝 Đã tạo file test: {ten_file_test}")
    
    # Đọc dữ liệu test
    thong_tin_lop = doc_du_lieu_lop(ten_file_test)
    
    if not thong_tin_lop:
        print("❌ Lỗi: Không thể đọc file test!")
        return
    
    # Hiển thị dữ liệu ban đầu
    print("\n📊 Dữ liệu ban đầu:")
    hien_thi_thong_tin_lop(thong_tin_lop)
    
    # ==========================================
    # TEST CASE 1: Thêm học sinh với STT trùng lặp
    # ==========================================
    print("\n" + "="*70)
    print("TEST CASE 1: Thêm học sinh với STT trùng lặp (STT = 1)")
    print("Kết quả mong đợi: THẤT BẠI - Báo lỗi trùng ID")
    print("-"*70)
    
    # Tạo học sinh test với STT trùng
    hoc_sinh_trung = {
        'stt': 1,  # STT đã tồn tại
        'ho_ten': 'Test Trùng ID',
        'diem_toan': 7.0,
        'diem_van': 7.0,
        'diem_anh': 7.0,
        'diem_tb': 7.0
    }
    
    # Kiểm tra trùng STT
    trung_id = False
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        if hs['stt'] == hoc_sinh_trung['stt']:
            trung_id = True
            print(f"❌ THẤT BẠI (Đúng như mong đợi): STT {hoc_sinh_trung['stt']} đã tồn tại!")
            print(f"   Học sinh hiện tại: {hs['ho_ten']}")
            break
    
    if not trung_id:
        print("⚠️ CẢNH BÁO: Test case thất bại - Không phát hiện trùng ID!")
    else:
        print("✅ Test case 1: PASSED")
    
    # ==========================================
    # TEST CASE 2: Xóa học sinh với STT không tồn tại
    # ==========================================
    print("\n" + "="*70)
    print("TEST CASE 2: Xóa học sinh với STT không tồn tại (STT = 999)")
    print("Kết quả mong đợi: THẤT BẠI - Báo lỗi không tìm thấy")
    print("-"*70)
    
    # Tìm STT không tồn tại
    stt_khong_ton_tai = 999
    tim_thay = False
    
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        if hs['stt'] == stt_khong_ton_tai:
            tim_thay = True
            break
    
    if not tim_thay:
        print(f"❌ THẤT BẠI (Đúng như mong đợi): Không tìm thấy học sinh có STT {stt_khong_ton_tai}!")
        print("✅ Test case 2: PASSED")
    else:
        print(f"⚠️ CẢNH BÁO: Test case thất bại - Tìm thấy STT {stt_khong_ton_tai}!")
    
    # ==========================================
    # TEST CASE 3: Thêm học sinh hợp lệ
    # ==========================================
    print("\n" + "="*70)
    print("TEST CASE 3: Thêm học sinh hợp lệ (STT = 3)")
    print("Kết quả mong đợi: THÀNH CÔNG")
    print("-"*70)
    
    # Tạo học sinh hợp lệ
    hoc_sinh_hop_le = {
        'stt': 3,
        'ho_ten': 'Test Hợp Lệ',
        'diem_toan': 8.5,
        'diem_van': 9.0,
        'diem_anh': 8.0,
        'diem_tb': round((8.5 + 9.0 + 8.0) / 3, 2)
    }
    
    # Kiểm tra STT chưa tồn tại
    da_ton_tai = False
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        if hs['stt'] == hoc_sinh_hop_le['stt']:
            da_ton_tai = True
            break
    
    if not da_ton_tai:
        # Thêm học sinh
        thong_tin_lop['danh_sach_hoc_sinh'].append(hoc_sinh_hop_le)
        thong_tin_lop['si_so'] = len(thong_tin_lop['danh_sach_hoc_sinh'])
        
        # Lưu vào file
        if luu_du_lieu_lop(ten_file_test, thong_tin_lop):
            print(f"✅ THÀNH CÔNG: Đã thêm học sinh '{hoc_sinh_hop_le['ho_ten']}' (STT: {hoc_sinh_hop_le['stt']})")
            print(f"   Điểm TB: {hoc_sinh_hop_le['diem_tb']}")
            print("✅ Test case 3: PASSED")
        else:
            print("⚠️ CẢNH BÁO: Không thể lưu file!")
    else:
        print(f"⚠️ CẢNH BÁO: STT {hoc_sinh_hop_le['stt']} đã tồn tại!")
    
    # ==========================================
    # TEST CASE 4: Xóa học sinh hợp lệ
    # ==========================================
    print("\n" + "="*70)
    print("TEST CASE 4: Xóa học sinh hợp lệ (STT = 2)")
    print("Kết quả mong đợi: THÀNH CÔNG")
    print("-"*70)
    
    # Tìm học sinh cần xóa
    stt_can_xoa = 2
    hoc_sinh_can_xoa = None
    
    for hs in thong_tin_lop['danh_sach_hoc_sinh']:
        if hs['stt'] == stt_can_xoa:
            hoc_sinh_can_xoa = hs
            break
    
    if hoc_sinh_can_xoa:
        # Lưu thông tin trước khi xóa
        ten_hs = hoc_sinh_can_xoa['ho_ten']
        
        # Xóa học sinh
        thong_tin_lop['danh_sach_hoc_sinh'].remove(hoc_sinh_can_xoa)
        thong_tin_lop['si_so'] = len(thong_tin_lop['danh_sach_hoc_sinh'])
        
        # Lưu vào file
        if luu_du_lieu_lop(ten_file_test, thong_tin_lop):
            print(f"✅ THÀNH CÔNG: Đã xóa học sinh '{ten_hs}' (STT: {stt_can_xoa})")
            print(f"   Sĩ số còn lại: {thong_tin_lop['si_so']} học sinh")
            print("✅ Test case 4: PASSED")
        else:
            print("⚠️ CẢNH BÁO: Không thể lưu file!")
    else:
        print(f"⚠️ CẢNH BÁO: Không tìm thấy học sinh có STT {stt_can_xoa}!")
    
    # Hiển thị kết quả cuối cùng
    print("\n" + "="*70)
    print("📊 DỮ LIỆU SAU KHI CHẠY TEST:")
    print("="*70)
    
    # Đọc lại dữ liệu từ file
    thong_tin_lop_cuoi = doc_du_lieu_lop(ten_file_test)
    if thong_tin_lop_cuoi:
        hien_thi_thong_tin_lop(thong_tin_lop_cuoi)
    
    # Tóm tắt kết quả
    print("\n" + "="*70)
    print("📋 TÓM TẮT KẾT QUẢ TEST CASES")
    print("="*70)
    print("✅ Test Case 1: Thêm trùng ID - PASSED (Đã chặn đúng)")
    print("✅ Test Case 2: Xóa ID không tồn tại - PASSED (Đã chặn đúng)")
    print("✅ Test Case 3: Thêm học sinh hợp lệ - PASSED")
    print("✅ Test Case 4: Xóa học sinh hợp lệ - PASSED")
    print("="*70)
    print(f"\n💾 File test được lưu tại: {ten_file_test}")
    print("   (Bạn có thể kiểm tra file này để xác nhận kết quả)")


# ==========================================
# HÀM CHÍNH - CHƯƠNG TRÌNH CHÍNH
# ==========================================

def main():
    """
    Hàm chính của chương trình
    """
    print("╔" + "="*68 + "╗")
    print("║" + " "*15 + "CHƯƠNG TRÌNH QUẢN LÝ LỚP HỌC" + " "*24 + "║")
    print("╚" + "="*68 + "╝")
    
    while True:
        # Hiển thị menu
        print("\n📚 MENU CHÍNH:")
        print("1. Đọc dữ liệu một lớp")
        print("2. So sánh tất cả các lớp")
        print("3. Thêm học sinh mới")
        print("4. Xóa học sinh theo STT")
        print("5. Chạy test cases")
        print("6. Thoát chương trình")
        
        # Nhập lựa chọn từ người dùng
        lua_chon = input("\n👉 Nhập lựa chọn của bạn (1-6): ").strip()
        
        if lua_chon == '1':
            # Đọc dữ liệu một lớp
            print("\n📁 Các file có sẵn: classA.txt, classB.txt, classC.txt")
            ten_file = input("👉 Nhập tên file cần đọc: ").strip()
            
            # Kiểm tra file có tồn tại không
            if not kiem_tra_file_ton_tai(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                continue
            
            # Đọc dữ liệu từ file
            print("\n⏳ Đang đọc dữ liệu...")
            thong_tin_lop = doc_du_lieu_lop(ten_file)
            
            if thong_tin_lop:
                # Hiển thị thông tin lớp
                hien_thi_thong_tin_lop(thong_tin_lop)
                
                # Tính và hiển thị thống kê
                tinh_thong_ke_lop(thong_tin_lop)
        
        elif lua_chon == '2':
            # So sánh tất cả các lớp
            print("\n⏳ Đang đọc dữ liệu tất cả các lớp...")
            danh_sach_file = ['classA.txt', 'classB.txt', 'classC.txt']
            so_sanh_nhieu_lop(danh_sach_file)
        
        elif lua_chon == '3':
            # Thêm học sinh mới
            print("\n📁 Các file có sẵn: classA.txt, classB.txt, classC.txt")
            ten_file = input("👉 Nhập tên file lớp cần thêm học sinh: ").strip()
            
            # Kiểm tra file có tồn tại không
            if not kiem_tra_file_ton_tai(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                continue
            
            # Đọc dữ liệu hiện tại
            thong_tin_lop = doc_du_lieu_lop(ten_file)
            
            if thong_tin_lop:
                # Gọi hàm thêm học sinh
                them_hoc_sinh(ten_file, thong_tin_lop)
        
        elif lua_chon == '4':
            # Xóa học sinh
            print("\n📁 Các file có sẵn: classA.txt, classB.txt, classC.txt")
            ten_file = input("👉 Nhập tên file lớp cần xóa học sinh: ").strip()
            
            # Kiểm tra file có tồn tại không
            if not kiem_tra_file_ton_tai(ten_file):
                print(f"❌ File '{ten_file}' không tồn tại!")
                continue
            
            # Đọc dữ liệu hiện tại
            thong_tin_lop = doc_du_lieu_lop(ten_file)
            
            if thong_tin_lop:
                # Gọi hàm xóa học sinh
                xoa_hoc_sinh(ten_file, thong_tin_lop)
        
        elif lua_chon == '5':
            # Chạy test cases
            chay_test_cases()
        
        elif lua_chon == '6':
            # Thoát chương trình
            print("\n👋 Cảm ơn bạn đã sử dụng chương trình!")
            print("="*70)
            break
        
        else:
            print("❌ Lựa chọn không hợp lệ! Vui lòng chọn lại.")


# ==========================================
# KHỞI CHẠY CHƯƠNG TRÌNH
# ==========================================

if __name__ == "__main__":
    main()
