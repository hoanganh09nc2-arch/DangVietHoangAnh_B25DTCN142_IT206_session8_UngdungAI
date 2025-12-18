#include <stdio.h>
#include <string.h>
#include <stdlib.h>

#define MAX_STUDENTS 10

struct Student {
    int id;
    char name[50];
    int age;
    float gpa;
};

// Hàm nh?p danh sách sinh viên t? bàn phím
void inputStudents(struct Student students[MAX_STUDENTS], int *count) {
    printf("Nhap so luong sinh vien (toi da %d): ", MAX_STUDENTS);
    scanf("%d", count);
    getchar();
    for (int i = 0; i < *count; i++) {
        printf("Nhap thong tin sinh vien thu %d\n", i + 1);

        printf("Nhap ID: ");
        scanf("%d", &students[i].id);
        getchar();

        printf("Nhap ten sinh vien: ");
        fgets(students[i].name, sizeof(students[i].name), stdin);
        students[i].name[strcspn(students[i].name, "\n")] = '\0';

        printf("Nhap tuoi cua sinh vien: ");
        scanf("%d", &students[i].age);
        getchar();

        printf("Nhap GPA: ");
        scanf("%f", &students[i].gpa);
        getchar();
    }
}

// Hàm l?u danh sách sinh viên vào file tên b?t k? (t?c là t?ng l?p có file riêng)
void saveToFile(const char *filename, const struct Student students[], int n) {
    // M? file t??ng ?ng v?i l?p (classA.txt, classB.txt, ...)
    FILE *fp = fopen(filename, "w");
    if (fp == NULL) {
        printf("Khong the mo file %s de ghi.\n", filename);
        return;
    }

    // Ghi tiêu ?? c?t vào file
    fprintf(fp, "%-5s %-20s %-5s %-5s\n", "ID", "Name", "Age", "GPA");
    // Ghi t?ng sinh viên
    for (int i = 0; i < n; i++) {
        fprintf(fp, "%-5d %-20s %-5d %-5.2f\n", 
                students[i].id, students[i].name, students[i].age, students[i].gpa);
    }

    fclose(fp);
    printf("Da luu danh sach sinh vien vao file %s\n", filename);
}

// Hàm ??c danh sách sinh viên t? file tên b?t k?
int readFromFile(const char *filename, struct Student students[MAX_STUDENTS]) {
    // Yêu c?u nh?p tên file và m? file
    FILE *fp = fopen(filename, "r");
    if (fp == NULL) {
        printf("Khong the mo file %s de doc.\n", filename);
        return 0;
    }

    char line[100];
    // ??c tiêu ?? (b? qua d?ng ??u)
    fgets(line, sizeof(line), fp);

    int count = 0;
    // ??c t?ng d?ng và l?y thông tin t?ng b?n sinh viên
    while (fgets(line, sizeof(line), fp) && count < MAX_STUDENTS) {
        // ??c các tr??ng theo ?úng ??nh d?ng ?? l?u bên trên
        sscanf(line, "%d %49[^0-9] %d %f",
               &students[count].id,
               students[count].name,
               &students[count].age,
               &students[count].gpa);

        // Lo?i b? kho?ng tr?ng cu?i tên (n?u có)
        char *end = students[count].name + strlen(students[count].name) - 1;
        while (end > students[count].name && (*end == ' ' || *end == '\t')) {
            *end = '\0';
            --end;
        }

        count++;
    }
    fclose(fp);
    return count;
}

// In danh sách ra màn h?nh
void printStudents(const struct Student students[], int n) {
    printf("%-5s %-20s %-5s %-5s\n", "ID", "Name", "Age", "GPA");
    for (int i = 0; i < n; i++) {
        printf("%-5d %-20s %-5d %-5.2f\n", 
               students[i].id, students[i].name, students[i].age, students[i].gpa);
    }
}

// Tính ?i?m GPA trung b?nh c?a l?p
float calcAverageGPA(const struct Student students[], int n) {
    if (n == 0) return 0.0f;
    float sum = 0.0f;
    for (int i = 0; i < n; i++) {
        sum += students[i].gpa;
    }
    return sum / n;
}

// T?m v? trí sinh viên theo ID
int findStudentByID(const struct Student students[], int n, int id) {
    for (int i = 0; i < n; i++) {
        if (students[i].id == id) {
            return i;
        }
    }
    return -1;
}

// Nh?p ID t?m ki?m t? ng??i dùng
int inputSearchID() {
    int id;
    printf("Nhap ID can tim: ");
    scanf("%d", &id);
    getchar();
    return id;
}

void printStudent(const struct Student* s) {
    printf("%-5s %-20s %-5s %-5s\n", "ID", "Name", "Age", "GPA");
    printf("%-5d %-20s %-5d %-5.2f\n", s->id, s->name, s->age, s->gpa);
}

// ==== Bubble Sort gi?m d?n theo GPA ====
void sortStudentsByGPADesc(struct Student students[], int n) {
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (students[j].gpa < students[j + 1].gpa) {
                struct Student temp = students[j];
                students[j] = students[j + 1];
                students[j + 1] = temp;
            }
        }
    }
}

// Sinh d? li?u gi? l?p cho classA.txt
void generateData_ClassA() {
    struct Student students[] = {
        {1, "Nguyen Van A1", 20, 3.5},
        {2, "Tran Thi B1", 21, 3.8},
        {3, "Le Van C1", 19, 3.2},
        {4, "Pham Van D1", 22, 2.9},
        {5, "Do Thi E1", 20, 3.6}
    };
    saveToFile("classA.txt", students, 5);
}

// Sinh d? li?u gi? l?p cho classB.txt
void generateData_ClassB() {
    struct Student students[] = {
        {1, "Nguyen Van A2", 18, 2.8},
        {2, "Do Thi B2", 19, 3.1},
        {3, "Tran Van C2", 20, 2.5},
        {4, "Le Thi D2", 22, 3.7},
        {5, "Pham Van E2", 20, 2.9},
        {6, "Nguyen Van F2", 21, 3.3}
    };
    saveToFile("classB.txt", students, 6);
}

// Sinh d? li?u gi? l?p cho classC.txt
void generateData_ClassC() {
    struct Student students[] = {
        {1, "Bui Thi A3", 23, 2.5},
        {2, "Pham Van B3", 22, 3.0},
        {3, "Do Van C3", 21, 2.7},
        {4, "Hoang Thi D3", 22, 2.8}
    };
    saveToFile("classC.txt", students, 4);
}

// Hàm sinh t? ??ng d? li?u 3 l?p
void generateAllDemoClasses() {
    // Ghi chú: G?i t?ng hàm ?? t?o file d? li?u m?u cho 3 l?p
    generateData_ClassA();
    generateData_ClassB();
    generateData_ClassC();
    printf("=== Da sinh du lieu mau cho ca 3 lop: classA.txt, classB.txt, classC.txt ===\n");
}

// ======================== MAIN =============================
int main() {
    struct Student students[MAX_STUDENTS];
    int count = 0;
    char filename[100];

    // Menu chi ti?t v? x? l? ?a l?p và file
    printf("=============== QUAN LY DA LOP HOC ===============\n");
    printf("1. Nhap du lieu va luu vao file cua mot lop moi\n");
    printf("2. Mo file lop va in ra man hinh\n");
    printf("3. Tra cuu sinh vien theo ID tu file lop\n");
    printf("4. Sinh du lieu mau cho 3 lop (classA.txt, classB.txt, classC.txt)\n");
    printf("5. Test sap xep giam dan GPA voi file lop\n");
    printf("Chon chuc nang (1-5): ");

    int choice;
    scanf("%d", &choice);
    getchar();

    if (choice == 1) {
        // ==== Nh?p tên file cho l?p (ví d? classA.txt) ====
        printf("Nhap ten file de luu danh sach lop (vi du: classA.txt): ");
        fgets(filename, sizeof(filename), stdin);
        filename[strcspn(filename, "\n")] = '\0';

        // ==== Nh?p danh sách sinh viên và l?u vào file c?a l?p t??ng ?ng ====
        inputStudents(students, &count);
        saveToFile(filename, students, count);

    } else if (choice == 2) {
        // ==== Nh?p tên file l?p mu?n ??c ====
        printf("Nhap ten file lop muon doc (vi du: classA.txt): ");
        fgets(filename, sizeof(filename), stdin);
        filename[strcspn(filename, "\n")] = '\0';

        // ==== ??c d? li?u t? file l?p và in ra ====
        count = readFromFile(filename, students);

        if (count > 0) {
            printf("Danh sach sinh vien trong lop (%s):\n", filename);
            printStudents(students, count);
            float avg = calcAverageGPA(students, count);
            printf("GPA trung binh cua lop la: %.2f\n", avg);
        }

    } else if (choice == 3) {
        // ==== Nh?p tên file l?p, ??c danh sách, th?c hi?n t?m ki?m ID ====
        printf("Nhap ten file lop can tra cuu (vi du: classA.txt): ");
        fgets(filename, sizeof(filename), stdin);
        filename[strcspn(filename, "\n")] = '\0';
        count = readFromFile(filename, students);

        if (count > 0) {
            int searchID = inputSearchID();
            int idx = findStudentByID(students, count, searchID);
            if (idx != -1) {
                printf("Thong tin sinh vien tim thay:\n");
                printStudent(&students[idx]);
            } else {
                printf("Khong tim thay.\n");
            }
        } else {
            printf("Khong co du lieu sinh vien de tra cuu.\n");
        }

    } else if (choice == 4) {
        // ==== Sinh d? li?u m?u cho c? 3 l?p ====
        generateAllDemoClasses();

    } else if (choice == 5) {
        // ==== Nh?p tên file l?p mu?n s?p x?p danh sách ====
        printf("Nhap ten file lop muon sap xep (vi du: classA.txt): ");
        fgets(filename, sizeof(filename), stdin);
        filename[strcspn(filename, "\n")] = '\0';
        count = readFromFile(filename, students);

        if (count > 0) {
            printf("Danh sach truoc khi sap xep:\n");
            printStudents(students, count);
            sortStudentsByGPADesc(students, count);
            printf("Danh sach sau khi sap xep GPA giam dan:\n");
            printStudents(students, count);
        } else {
            printf("Khong doc duoc du lieu tu file lop.\n");
        }

    } else {
        printf("Lua chon khong hop le.\n");
    }

    return 0;
}
