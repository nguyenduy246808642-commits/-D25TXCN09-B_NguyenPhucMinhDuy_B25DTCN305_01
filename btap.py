students = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
]


def calculate_average(math, physics, chemistry):
    return round((math + physics + chemistry) / 3, 2)


def classify_student(avg):
    if avg < 5:
        return "Yeu"
    elif avg < 7:
        return "Trung Binh"
    elif avg < 8:
        return "Kha"
    return "Gioi"


def input_score(subject):
    while True:
        try:
            score = float(input(f"Nhap diem {subject}: "))
            if 0 <= score <= 10:
                return score
            print("Diem phai nam trong khoang 0 - 10")
        except ValueError:
            print("Vui long nhap so hop le")


def print_header():
    print("-" * 90)
    print(
        f"{'ID':<10}"
        f"{'Ten':<25}"
        f"{'Toan':<10}"
        f"{'Ly':<10}"
        f"{'Hoa':<10}"
        f"{'TB':<10}"
        f"{'Xep Loai'}"
    )
    print("-" * 90)


def print_student(student):
    print(
        f"{student['id']:<10}"
        f"{student['ten']:<25}"
        f"{student['diem_toan']:<10}"
        f"{student['diem_ly']:<10}"
        f"{student['diem_hoa']:<10}"
        f"{student['diem_tb']:<10}"
        f"{student['xep_loai']}"
    )


def display_students():
    if not students:
        print("Danh sach sinh vien rong")
        return

    print_header()

    for student in students:
        print_student(student)


def add_student():
    student_id = input("Nhap ma sinh vien: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("Ma sinh vien da ton tai")
            return

    name = input("Nhap ten sinh vien: ").strip()

    math = input_score("Toan")
    physics = input_score("Ly")
    chemistry = input_score("Hoa")

    avg = calculate_average(math, physics, chemistry)
    rank = classify_student(avg)

    students.append({
        "id": student_id,
        "ten": name,
        "diem_toan": math,
        "diem_ly": physics,
        "diem_hoa": chemistry,
        "diem_tb": avg,
        "xep_loai": rank
    })

    print("Them sinh vien thanh cong")


def update_student():
    student_id = input("Nhap ma sinh vien can sua: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():

            print("Nhap diem moi")

            student["diem_toan"] = input_score("Toan")
            student["diem_ly"] = input_score("Ly")
            student["diem_hoa"] = input_score("Hoa")

            student["diem_tb"] = calculate_average(
                student["diem_toan"],
                student["diem_ly"],
                student["diem_hoa"]
            )

            student["xep_loai"] = classify_student(
                student["diem_tb"]
            )

            print("Cap nhat thanh cong")
            return

    print("Khong tim thay sinh vien")


def delete_student():
    student_id = input("Nhap ma sinh vien can xoa: ").strip()

    for i in range(len(students)):
        if students[i]["id"].lower() == student_id.lower():

            confirm = input(
                f"Ban co chac muon xoa {students[i]['ten']}? (y/n): "
            ).lower()

            if confirm == "y":
                students.pop(i)
                print("Xoa thanh cong")
            else:
                print("Da huy thao tac xoa")

            return

    print("Khong tim thay sinh vien")


def search_student():
    keyword = input("Nhap ma SV hoac ten: ").lower().strip()

    result = []

    for student in students:
        if (
            keyword == student["id"].lower()
            or keyword in student["ten"].lower()
        ):
            result.append(student)

    if not result:
        print("Khong tim thay sinh vien")
        return

    print_header()

    for student in result:
        print_student(student)


def sort_students():
    print("1. Sap xep theo diem TB giam dan")
    print("2. Sap xep theo ten A-Z")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        students.sort(
            key=lambda student: student["diem_tb"],
            reverse=True
        )
        print("Da sap xep theo diem TB")

    elif choice == "2":
        students.sort(
            key=lambda student: student["ten"].lower()
        )
        print("Da sap xep theo ten")

    else:
        print("Lua chon khong hop le")


def statistics():
    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for student in students:
        if student["xep_loai"] == "Gioi":
            gioi += 1
        elif student["xep_loai"] == "Kha":
            kha += 1
        elif student["xep_loai"] == "Trung Binh":
            trung_binh += 1
        else:
            yeu += 1

    print(f"Gioi: {gioi}")
    print(f"Kha: {kha}")
    print(f"Trung Binh: {trung_binh}")
    print(f"Yeu: {yeu}")


def highest_lowest_student():
    if not students:
        print("Danh sach rong")
        return

    max_student = max(
        students,
        key=lambda student: student["diem_tb"]
    )

    min_student = min(
        students,
        key=lambda student: student["diem_tb"]
    )

    print("\nSinh vien co diem cao nhat")
    print_header()
    print_student(max_student)

    print("\nSinh vien co diem thap nhat")
    print_header()
    print_student(min_student)


def classify_all_students():
    if not students:
        print("Danh sach rong")
        return

    print("-" * 50)

    for student in students:
        print(
            f"{student['id']} - "
            f"{student['ten']} - "
            f"{student['xep_loai']}"
        )

    print("-" * 50)


def menu():
    print("\n===== QUAN LY SINH VIEN =====")
    print("1. Hien thi danh sach")
    print("2. Them sinh vien")
    print("3. Cap nhat sinh vien")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Sap xep danh sach")
    print("7. Thong ke hoc luc")
    print("8. Sinh vien cao nhat/thap nhat")
    print("9. Phan loai hoc luc")
    print("10. Thoat")


while True:
    menu()

    try:
        choice = int(input("Nhap lua chon: "))
    except ValueError:
        print("Vui long nhap mot so")
        continue

    match choice:
        case 1:
            display_students()

        case 2:
            add_student()

        case 3:
            update_student()

        case 4:
            delete_student()

        case 5:
            search_student()

        case 6:
            sort_students()

        case 7:
            statistics()

        case 8:
            highest_lowest_student()

        case 9:
            classify_all_students()

        case 10:
            print("Cam on ban da su dung chuong trinh")
            break

        case _:
            print("Lua chon khong hop le")