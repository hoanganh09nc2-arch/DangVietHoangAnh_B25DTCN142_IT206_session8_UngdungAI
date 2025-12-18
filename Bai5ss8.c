#include <stdio.h>
#include <string.h>

// Dinh nghia struct Student
struct Student {
    int id;
    char name[50];
    int age;
    float gpa;
};

// Ham nhap du lieu sinh vien tu ban phim
void inputStudents(struct Student students[], int n) {
    for (int i = 0; i < n; i++) {
        printf("\n--- Nhap thong tin sinh vien thu %d ---\n", i + 1);

        printf("Nhap ID: ");
        scanf("%d", &students[i].id);

        // Xoa bo dem sau scanf
        while (getchar() != '\n');

        printf("Nhap ho va ten: ");
        fgets(students[i].name, 50, stdin);
        // Xoa ky tu xuong dong o cuoi chuoi
        students[i].name[strcspn(students[i].name, "\n")] = '\0';

        printf("Nhap tuoi: ");
        scanf("%d", &students[i].age);

        printf("Nhap GPA: ");
        scanf("%f", &students[i].gpa);
    }
}

// Ham luu du lieu sinh vien vao file
void saveToFile(struct Student students[], int n) {
    FILE *file = fopen("students.txt", "w");

    if (file == NULL) {
        printf("Loi: Khong the mo file de ghi!\n");
        return;
    }

    // Ghi dong tieu de
    fprintf(file, "ID\tName\tAge\tGPA\n");

    // Ghi tung sinh vien vao file, moi sinh vien 1 dong
    for (int i = 0; i < n; i++) {
        fprintf(file, "%d\t%s\t%d\t%.2f\n", 
                students[i].id, 
                students[i].name, 
                students[i].age, 
                students[i].gpa);
    }

    // Dong file de dam bao du lieu duoc luu
    fclose(file);
    printf("Da luu thanh cong %d sinh vien vao file students.txt\n", n);
}

// Ham doc du lieu sinh vien tu file
int readFromFile(struct Student arr[], const char *filename) {
    FILE *file = fopen(filename, "r");

    if (file == NULL) {
        printf("Loi: Khong the mo file %s de doc!\n", filename);
        return 0;
    }

    char buffer[200];

    // Bo qua dong tieu de dau tien
    fgets(buffer, sizeof(buffer), file);

    int count = 0;

    // Doc tung sinh vien tu file
    // Su dung %[^\t] de doc chuoi co khoang trang cho den khi gap tab
    while (fscanf(file, "%d\t%[^\t]\t%d\t%f\n", 
                  &arr[count].id, 
                  arr[count].name, 
                  &arr[count].age, 
                  &arr[count].gpa) == 4) {
        count++;
    }

    // Dong file
    fclose(file);
    printf("Da doc thanh cong %d sinh vien tu file %s\n", count, filename);

    return count;
}

// Ham in bang danh sach sinh vien
void printStudentTable(struct Student students[], int size) {
    printf("\n");
    printf("=================================================================================\n");
    printf("%-10s %-30s %-10s %-10s\n", "ID", "Ho va Ten", "Tuoi", "GPA");
    printf("=================================================================================\n");

    for (int i = 0; i < size; i++) {
        printf("%-10d %-30s %-10d %-10.2f\n", 
               students[i].id, 
               students[i].name, 
               students[i].age, 
               students[i].gpa);
    }

    printf("=================================================================================\n");
    printf("\n");
}

/*
 * HAM: findStudentById
 * 
 * MO TA:
 *   Tim kiem sinh vien trong mang theo ID. 
 *   Neu tim thay, hien thi thong tin chi tiet cua sinh vien do.
 *   Neu khong tim thay hoac ID khong hop le (am), hien thi thong bao tuong ung.
 * 
 * THAM SO DAU VAO:
 *   - students[]: Mang chua danh sach sinh vien can tim kiem
 *   - size: So luong sinh vien hien co trong mang
 *   - searchId: ID cua sinh vien can tim kiem (so nguyen)
 * 
 * GIA TRI TRA VE:
 *   - Tra ve chi so (index) cua sinh vien trong mang neu tim thay (>= 0)
 *   - Tra ve -1 neu khong tim thay sinh vien
 *   - Tra ve -2 neu ID khong hop le (so am)
 * 
 * CHU Y:
 *   - ID phai la so duong de hop le
 *   - Ham duyet tuan tu qua mang, do phuc tap O(n)
 *   - Nen sap xep mang theo ID truoc neu can tim kiem nhieu lan
 */
int findStudentById(struct Student students[], int size, int searchId) {
    // Kiem tra ID hop le (khong duoc am)
    if (searchId < 0) {
        printf("\n[ERROR] ID khong hop le! ID phai la so duong.\n");
        return -2;
    }

    // Duyet qua tung sinh vien trong mang
    for (int i = 0; i < size; i++) {
        // Kiem tra xem ID cua sinh vien hien tai co khop voi ID can tim khong
        if (students[i].id == searchId) {
            // Da tim thay sinh vien!
            printf("\n=== TIM THAY SINH VIEN ===\n");
            printf("ID       : %d\n", students[i].id);
            printf("Ho va Ten: %s\n", students[i].name);
            printf("Tuoi     : %d\n", students[i].age);
            printf("GPA      : %.2f\n", students[i].gpa);
            printf("==========================\n");

            return i;  // Tra ve chi so cua sinh vien trong mang
        }
    }

    // Neu duyet het mang ma khong tim thay
    printf("\n[NOT FOUND] Khong tim thay sinh vien co ID = %d\n", searchId);
    return -1;
}

/*
 * HAM: testSearchFunction
 * 
 * MO TA:
 *   Ham test chuc nang tim kiem sinh vien theo ID.
 *   Test cac truong hop: ID ton tai, ID khong ton tai, va ID am.
 * 
 * THAM SO DAU VAO:
 *   - students[]: Mang sinh vien de test
 *   - size: So luong sinh vien trong mang
 */
void testSearchFunction(struct Student students[], int size) {
    printf("\n");
    printf("================================================================================\n");
    printf("===               BAT DAU TEST CHUC NANG TIM KIEM SINH VIEN                 ===\n");
    printf("================================================================================\n");

    // Test case 1: ID ton tai trong mang
    printf("\n--- TEST CASE 1: Tim kiem ID ton tai ---\n");
    printf("Mo ta: Tim sinh vien co ID = 1 (nen tim thay)\n");
    int result1 = findStudentById(students, size, 1);
    printf("Ket qua: %s (index = %d)\n", 
           result1 >= 0 ? "PASS - Tim thay" : "FAIL - Khong tim thay", result1);

    // Test case 2: ID khong ton tai trong mang
    printf("\n--- TEST CASE 2: Tim kiem ID khong ton tai ---\n");
    printf("Mo ta: Tim sinh vien co ID = 9999 (nen khong tim thay)\n");
    int result2 = findStudentById(students, size, 9999);
    printf("Ket qua: %s (return value = %d)\n", 
           result2 == -1 ? "PASS - Khong tim thay" : "FAIL - Ket qua sai", result2);

    // Test case 3: ID am (khong hop le)
    printf("\n--- TEST CASE 3: Tim kiem voi ID am (khong hop le) ---\n");
    printf("Mo ta: Tim sinh vien co ID = -5 (ID khong hop le)\n");
    int result3 = findStudentById(students, size, -5);
    printf("Ket qua: %s (return value = %d)\n", 
           result3 == -2 ? "PASS - Phat hien ID khong hop le" : "FAIL - Ket qua sai", result3);

    // Test case 4: ID = 0 (truong hop bien)
    printf("\n--- TEST CASE 4: Tim kiem voi ID = 0 (truong hop bien) ---\n");
    printf("Mo ta: Tim sinh vien co ID = 0\n");
    int result4 = findStudentById(students, size, 0);
    printf("Ket qua: %s (return value = %d)\n", 
           result4 == -1 ? "PASS - Khong tim thay" : "INFO - Co sinh vien ID = 0", result4);

    printf("\n================================================================================\n");
    printf("===                        KET THUC TEST                                     ===\n");
    printf("================================================================================\n\n");
}

int main() {
    // Khai bao mang 2 sinh vien
    struct Student students[2];
    int n = 2;

    printf("=== CHUONG TRINH QUAN LY SINH VIEN ===\n");
    printf("Nhap thong tin cho %d sinh vien:\n", n);

    // Nhap du lieu cho 2 sinh vien
    inputStudents(students, n);

    // Luu du lieu vao file
    printf("\n");
    saveToFile(students, n);

    // In bang danh sach sinh vien vua nhap
    printf("\n=== DANH SACH SINH VIEN VUA NHAP ===");
    printStudentTable(students, n);

    // Doc lai du lieu tu file va hien thi
    printf("\n=== DOC DU LIEU TU FILE ===\n");
    struct Student studentsFromFile[100];  // Mang de luu du lieu doc tu file
    int count = readFromFile(studentsFromFile, "students.txt");

    if (count > 0) {
        printf("\n=== DANH SACH SINH VIEN TU FILE ===");
        printStudentTable(studentsFromFile, count);
    } else {
        printf("Khong co du lieu de hien thi.\n");
    }

    // Chay cac test case tu dong cho ham tim kiem
    testSearchFunction(studentsFromFile, count);

    // Cho phep nguoi dung tim kiem sinh vien
    printf("=== TIM KIEM SINH VIEN ===\n");
    int searchId;
    printf("Nhap ID sinh vien can tim: ");
    scanf("%d", &searchId);

    // Goi ham tim kiem
    findStudentById(studentsFromFile, count, searchId);

    return 0;
}
