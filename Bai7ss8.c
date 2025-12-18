#include <stdio.h>
#include <string.h>

// Dinh nghia cau truc sinh vien
typedef struct {
    char ten[50];
    float diemGPA;
} SinhVien;

// Ham sap xep sinh vien theo GPA giam dan (Bubble Sort)
void sapXepTheoGPA(SinhVien danhSach[], int soLuong) {
    // Bubble Sort: so sanh tung cap phan tu va doi cho neu sai thu tu
    for (int i = 0; i < soLuong - 1; i++) {
        // Moi vong lap day phan tu lon nhat len cuoi
        for (int j = 0; j < soLuong - i - 1; j++) {
            // So sanh 2 phan tu lien ke
            // Neu phan tu truoc nho hon phan tu sau thi doi cho
            if (danhSach[j].diemGPA < danhSach[j + 1].diemGPA) {
                // Doi cho 2 sinh vien
                SinhVien temp = danhSach[j];
                danhSach[j] = danhSach[j + 1];
                danhSach[j + 1] = temp;
            }
        }
    }
}

// Ham in danh sach sinh vien
void inDanhSach(SinhVien danhSach[], int soLuong, char tieuDe[]) {
    printf("\n%s\n", tieuDe);
    printf("===========================================\n");
    for (int i = 0; i < soLuong; i++) {
        printf("%d. %-20s - GPA: %.2f\n", i+1, danhSach[i].ten, danhSach[i].diemGPA);
    }
    printf("===========================================\n");
}

// Ham tinh diem trung binh cua ca lop
float tinhGPATrungBinh(SinhVien danhSach[], int soLuong) {
    // Xu ly truong hop danh sach trong
    if (soLuong == 0) {
        printf("Danh sach trong, khong the tinh diem trung binh\n");
        return 0;
    }

    // Bien tong tich luy - dung de cong don tat ca cac diem
    float tongDiem = 0;

    // Vong lap for de cong don diem cua tung sinh vien
    for (int i = 0; i < soLuong; i++) {
        tongDiem += danhSach[i].diemGPA;
    }

    // Tinh diem trung binh bang cach chia tong cho so luong
    float diemTrungBinh = tongDiem / soLuong;

    return diemTrungBinh;
}

int main() {
    printf("+--------------------------------------------------------------+\n");
    printf("¦        CHUONG TRINH QUAN LY VA SAP XEP SINH VIEN           ¦\n");
    printf("+--------------------------------------------------------------+\n");

    // ============================================
    // TEST CASE 1: DANH SACH NGAU NHIEN
    // ============================================
    printf("\n\n>>> TEST CASE 1: DANH SACH GPA NGAU NHIEN <<<\n");
    SinhVien danhSachNgauNhien[10] = {
        {"Nguyen Van An", 3.5},
        {"Tran Thi Binh", 3.8},
        {"Le Van Cuong", 2.9},
        {"Pham Thi Dung", 3.6},
        {"Hoang Van Em", 3.2},
        {"Vo Thi Phuong", 3.9},
        {"Dang Van Giang", 2.7},
        {"Bui Thi Hoa", 3.4},
        {"Ngo Van Khanh", 3.1},
        {"Truong Thi Lan", 3.7}
    };

    inDanhSach(danhSachNgauNhien, 10, "TRUOC KHI SAP XEP:");
    float diemTB1 = tinhGPATrungBinh(danhSachNgauNhien, 10);
    printf("Diem GPA trung binh: %.2f\n", diemTB1);

    sapXepTheoGPA(danhSachNgauNhien, 10);
    inDanhSach(danhSachNgauNhien, 10, "SAU KHI SAP XEP (GIAM DAN):");

    // ============================================
    // TEST CASE 2: GPA BANG NHAU
    // ============================================
    printf("\n\n>>> TEST CASE 2: DANH SACH GPA BANG NHAU <<<\n");
    SinhVien danhSachBangNhau[5] = {
        {"Nguyen Van A", 3.5},
        {"Tran Van B", 3.5},
        {"Le Van C", 3.5},
        {"Pham Van D", 3.5},
        {"Hoang Van E", 3.5}
    };

    inDanhSach(danhSachBangNhau, 5, "TRUOC KHI SAP XEP:");
    float diemTB2 = tinhGPATrungBinh(danhSachBangNhau, 5);
    printf("Diem GPA trung binh: %.2f\n", diemTB2);

    sapXepTheoGPA(danhSachBangNhau, 5);
    inDanhSach(danhSachBangNhau, 5, "SAU KHI SAP XEP (GIAM DAN):");
    printf("=> Nhan xet: Danh sach khong thay doi vi tat ca GPA bang nhau!\n");

    // ============================================
    // TEST CASE 3: GPA TANG DAN SAN
    // ============================================
    printf("\n\n>>> TEST CASE 3: DANH SACH GPA TANG DAN SAN <<<\n");
    SinhVien danhSachTangDan[7] = {
        {"Sinh Vien 1", 2.0},
        {"Sinh Vien 2", 2.5},
        {"Sinh Vien 3", 3.0},
        {"Sinh Vien 4", 3.2},
        {"Sinh Vien 5", 3.5},
        {"Sinh Vien 6", 3.7},
        {"Sinh Vien 7", 4.0}
    };

    inDanhSach(danhSachTangDan, 7, "TRUOC KHI SAP XEP (DANG TANG DAN):");
    float diemTB3 = tinhGPATrungBinh(danhSachTangDan, 7);
    printf("Diem GPA trung binh: %.2f\n", diemTB3);

    sapXepTheoGPA(danhSachTangDan, 7);
    inDanhSach(danhSachTangDan, 7, "SAU KHI SAP XEP (DAO NGUOC THANH GIAM DAN):");
    printf("=> Nhan xet: Danh sach da dao nguoc hoan toan!\n");

    // ============================================
    // TEST CASE 4: DANH SACH TRONG
    // ============================================
    printf("\n\n>>> TEST CASE 4: DANH SACH TRONG <<<\n");
    SinhVien danhSachTrong[0];
    printf("Test xu ly loi khi danh sach trong:\n");
    float diemTB4 = tinhGPATrungBinh(danhSachTrong, 0);
    printf("Ket qua tra ve: %.2f\n", diemTB4);

    printf("\n\n+--------------------------------------------------------------+\n");
    printf("¦                  CHUONG TRINH HOAN THANH!                   ¦\n");
    printf("+--------------------------------------------------------------+\n");


    return 0;
}
