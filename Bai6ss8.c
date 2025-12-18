#include <stdio.h>
#include <string.h>

// Dinh nghia cau truc sinh vien
typedef struct {
    char ten[50];
    float diemGPA;
} SinhVien;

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
    // Tao mang 10 sinh vien gia lap
    SinhVien danhSachLop[10] = {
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

    int soLuongSinhVien = 10;

    // In danh sach sinh vien
    printf("===== DANH SACH SINH VIEN =====\n");
    for (int i = 0; i < soLuongSinhVien; i++) {
        printf("%d. %-20s - GPA: %.2f\n", i+1, danhSachLop[i].ten, danhSachLop[i].diemGPA);
    }

    // Tinh va in diem trung binh
    float diemTB = tinhGPATrungBinh(danhSachLop, soLuongSinhVien);
    printf("\n================================\n");
    printf("Diem GPA trung binh cua ca lop: %.2f\n", diemTB);

    // Test truong hop danh sach trong
    printf("\n===== TEST DANH SACH TRONG =====\n");
    SinhVien danhSachTrong[0];
    float diemTB2 = tinhGPATrungBinh(danhSachTrong, 0);
    printf("Ket qua tra ve: %.2f\n", diemTB2);

    return 0;
}
