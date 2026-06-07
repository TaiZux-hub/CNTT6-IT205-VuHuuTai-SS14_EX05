'''
Phân tích và thiết kế giải pháp
Phân tích Input/Output

display_statements(records)
Input: records (list chứa các dictionary học viên).
Output: None.
Chức năng: Hiển thị toàn bộ thông tin và trạng thái điểm số của học viên.

find_student(records, student_id)
Input:
records: danh sách học viên.
student_id: mã học viên cần tìm.
Output:
Trả về vị trí (index) của học viên trong list.
Trả về -1 nếu không tìm thấy.
Chức năng: Tìm kiếm học viên dùng chung cho nhiều nghiệp vụ.

redeem_rewards(records)
Input: records.
Output: None.
Chức năng:
Trừ điểm ở current_points.
Cộng điểm vào spent_points.

appeal_score(records)
Input: records.
Output: None.
Chức năng:
Giảm spent_points.
Tăng current_points.
Tăng refunded_points.

activate_multiplier(records)
Input: records.
Output: None.
Chức năng:
Cập nhật hệ số nhân điểm mới.

grade_assignment(records)
Input: records.
Output: None.
Chức năng:
Tính điểm thực nhận.
Cộng điểm vào current_points.

check_positive_integer(message)
Input: Chuỗi thông báo nhập liệu.
Output: Số nguyên dương.
Chức năng:
Kiểm tra dữ liệu nhập cho các nghiệp vụ liên quan đến điểm..

check_multiplier()
Input: Không có.
Output: Hệ số hợp lệ kiểu float.
Chức năng:
Kiểm tra hệ số từ 1.0 đến 3.0.
Đề xuất giải pháp (Modular Design)

Tạo hàm:
find_student(records, student_id)
để xử lý việc tìm kiếm học viên.

Lợi ích:
Tránh lặp lại vòng lặp tìm kiếm trong các chức năng 2, 3, 4, 5.
Dễ bảo trì nếu sau này thay đổi cách tìm kiếm.
Giúp code ngắn gọn và dễ đọc.
Tăng khả năng tái sử dụng.
Thiết kế thuật toán

Chức năng 2: redeem_rewards(records)
Pseudocode

Nhập mã học viên
Chuẩn hóa mã thành chữ hoa

Tìm học viên
Nếu không tồn tại
    Thông báo lỗi
    Kết thúc

Nhập số điểm cần tiêu
Nếu điểm tiêu > current_points
    Thông báo không đủ điểm
    Kết thúc

current_points -= điểm tiêu
spent_points += điểm tiêu
Thông báo giao dịch thành công

Chức năng 5: grade_assignment(records)
Pseudocode

Nhập mã học viên
Chuẩn hóa mã

Tìm học viên

Nếu không tồn tại
    Thông báo lỗi
    Kết thúc

Nhập điểm gốc
Điểm thực nhận = điểm gốc * multiplier
current_points += điểm thực nhận
Hiển thị hệ số hiện tại
Hiển thị điểm thực nhận
Thông báo cộng điểm thành công
'''

student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


def find_student(records, student_id):
    for index, student in enumerate(records):
        if student["student_id"] == student_id:
            return index

    return -1


def check_positive_integer(message):
    while True:
        try:
            number = int(input(message).strip())

            if number > 0:
                return number

            print("Vui lòng nhập số nguyên dương!")

        except ValueError:
            print("Dữ liệu không hợp lệ!")


def check_multiplier():
    while True:
        try:
            multiplier = float(
                input("Nhập hệ số nhân mới (1.0 - 3.0): ").strip()
            )

            if 1.0 <= multiplier <= 3.0:
                return multiplier

            print(
                "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
            )

        except ValueError:
            print(
                "Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0"
            )


def get_status(points):
    if points < 500:
        return "Cần tích lũy thêm"

    elif points <= 1500:
        return "Thành viên tiềm năng"

    else:
        return "Thành viên ưu tú"


def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for index, student in enumerate(records, start=1):
        status = get_status(student["current_points"])

        print(
            f"{index}. "
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {status}"
        )

    print("----------------------")


def redeem_rewards(records):
    student_id = input(
        "Nhập mã học viên đổi quà: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    spend_points = check_positive_integer(
        "Nhập số điểm cần tiêu: "
    )

    if spend_points > records[index]["current_points"]:
        print("Số dư điểm không đủ để thực hiện giao dịch!")
        return

    records[index]["current_points"] -= spend_points
    records[index]["spent_points"] += spend_points

    print(
        f">> Giao dịch thành công! "
        f"'{records[index]['name']}' đã tiêu "
        f"{spend_points} điểm. "
        f"Số dư còn lại: "
        f"{records[index]['current_points']} điểm."
    )


def appeal_score(records):
    student_id = input(
        "Nhập mã học viên cần phúc khảo: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    refund_points = check_positive_integer(
        "Nhập số điểm hoàn lại: "
    )

    if refund_points > records[index]["spent_points"]:
        print(
            "Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!"
        )
        return

    records[index]["spent_points"] -= refund_points
    records[index]["current_points"] += refund_points
    records[index]["refunded_points"] += refund_points

    print(
        f">> Hoàn điểm thành công! "
        f"'{records[index]['name']}' được cộng lại "
        f"{refund_points} điểm."
    )


def activate_multiplier(records):
    student_id = input(
        "Nhập mã học viên nhận hệ số: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    multiplier = check_multiplier()

    records[index]["multiplier"] = multiplier

    print(
        f">> Đã kích hoạt hệ số x{multiplier} "
        f"cho học viên "
        f"'{records[index]['name']}'."
    )


def grade_assignment(records):
    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    base_points = check_positive_integer(
        "Nhập số điểm gốc đạt được: "
    )

    multiplier = records[index]["multiplier"]

    real_points = int(base_points * multiplier)

    records[index]["current_points"] += real_points

    print(
        f">> Hệ số hiện tại của "
        f"'{records[index]['name']}' là x{multiplier}."
    )

    print(
        f">> Điểm thực nhận: {real_points}."
    )

    print(
        f">> Đã cộng {real_points} điểm vào tài khoản!"
    )


def main():
    while True:
        print("""
===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====
1. Hiển thị sao kê điểm số
2. Đổi điểm lấy phần thưởng
3. Phúc khảo bài thi (Hoàn điểm)
4. Kích hoạt (Hệ số nhân điểm)
5. Chấm bài (thêm điểm)
6. Thoát chương trình
=====================================================
""")

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        match choice:
            case "1":
                display_statements(student_records)

            case "2":
                redeem_rewards(student_records)

            case "3":
                appeal_score(student_records)

            case "4":
                activate_multiplier(student_records)

            case "5":
                grade_assignment(student_records)

            case "6":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()