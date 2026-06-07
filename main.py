student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


# ================== HÀM PHỤ ==================

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def classify_student(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    else:
        return "Yếu"


# ================== CHỨC NĂNG 1 ==================

def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):
        avg = calculate_average(student)
        rank = classify_student(avg)

        print(
            f"{index}. [{student['student_id']}] {student['name']} "
            f"| Toán: {student['math']} "
            f"| Lý: {student['physics']} "
            f"| Hóa: {student['chemistry']} "
            f"| ĐTB: {avg:.2f} - {rank}"
        )

    print("---------------------------")


# ================== CHỨC NĂNG 2 ==================

def update_student_score(records):
    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    found_student = None

    for student in records:
        if student["student_id"] == student_id:
            found_student = student
            break

    if found_student is None:
        print(
            f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!"
        )
        return

    print("1. Toán")
    print("2. Lý")
    print("3. Hóa")

    choice = input("Chọn môn học: ")

    subject_map = {
        "1": "math",
        "2": "physics",
        "3": "chemistry"
    }

    if choice not in subject_map:
        print("Lựa chọn môn học không hợp lệ!")
        return

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))

            if 0 <= new_score <= 10:
                break

            print(
                "Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!"
            )

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    subject = subject_map[choice]
    found_student[subject] = new_score

    subject_name = {
        "math": "Toán",
        "physics": "Lý",
        "chemistry": "Hóa"
    }

    print(
        f">> Đã cập nhật điểm {subject_name[subject]} của sinh viên "
        f"'{found_student['name']}' thành {new_score}."
    )


# ================== CHỨC NĂNG 3 ==================

def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    pass_count = 0
    fail_count = 0

    for student in records:
        avg = calculate_average(student)

        if avg >= 5:
            pass_count += 1
        else:
            fail_count += 1

    total = len(records)

    pass_percent = pass_count / total * 100
    fail_percent = fail_count / total * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn: {pass_count} sinh viên "
        f"({pass_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt: {fail_count} sinh viên "
        f"({fail_percent:.2f}%)"
    )
    print("----------------------")


# ================== CHỨC NĂNG 4 ==================

def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    top_avg = calculate_average(top_student)

    for student in records[1:]:
        current_avg = calculate_average(student)

        if current_avg > top_avg:
            top_avg = current_avg
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(f"Điểm Trung Bình: {top_avg:.2f}")
    print(
        "Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!"
    )
    print("--------------------------")


# ================== MENU ==================

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")

        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_grades(student_records)

        elif choice == "2":
            update_student_score(student_records)

        elif choice == "3":
            generate_report(student_records)

        elif choice == "4":
            find_valedictorian(student_records)

        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()