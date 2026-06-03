grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên học sinh       | Điểm Toán | Điểm Anh | ĐTB")
    print("-------------------------------------------------------")
    for s in book:
        math, eng = s["info"]
        avg = (math + eng) / 2
        print(f"{s['id']} | {s['name']} | {math} | {eng} | {avg}")

def add_student(book):
    while True:
        student_id = input("Nhập mã học viên mới: ").strip().upper()
        if any(s["id"] == student_id for s in book):
            print(f"Mã học sinh {student_id} đã tồn tại, vui lòng nhập mã khác!")
            continue
        name = input("Nhập tên học sinh: ").strip().title()
        try:
            new_math = float(input("Nhập điểm môn Toán: "))
            new_eng = float(input("Nhập điểm môn Tiếng Anh: "))
            if not (0 <= new_math <= 10 and 0 <= new_eng <= 10):
                print("Điểm phải từ 0 đến 10!")
                continue
        except ValueError:
            print("Điểm nhập không hợp lệ, vui lòng nhập số!")
            continue
        book.append({"id": student_id, "name": name, "info": (new_math, new_eng)})
        print(f"Thành công: Đã thêm học sinh {student_id}!")
        break

def update_scores(book):
    student_id = input("Nhập mã sinh viên: ").strip().upper()
    student = None
    for s in book:
        if s["id"] == student_id:
            student = s
            break
    if student is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id}, vui lòng nhập lại!")
        return
    try:
        math_new = float(input("Nhập điểm môn Toán mới: "))
        eng_new = float(input("Nhập điểm môn Tiếng Anh mới: "))
        if not (0 <= math_new <= 10 and 0 <= eng_new <= 10):
            print("Điểm phải từ 0 đến 10!")
            return
    except ValueError:
        print("Điểm nhập không hợp lệ, vui lòng nhập số!")
        return
    student["info"] = (math_new, eng_new)
    print(f"Đã cập nhật thành công sinh viên {student_id}!")

def delete_student(book):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    for i, s in enumerate(book):
        if s["id"] == student_id:
            del book[i]
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id}!")
            return
    print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")

if __name__ == "__main__":
    while True:
        choice = int(input("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): """)).strip()
        
        match choice:
            case 1:
                display_grades(grade_book)
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
