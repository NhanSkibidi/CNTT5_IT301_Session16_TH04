"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    seat = str(text).strip().upper()
    # Ghế phải có ít nhất 2 ký tự: số hàng ở trước, chữ ở sau
    if len(seat) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text = seat[:-1]
    letter = seat[-1]
    if not row_text.isdigit():
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    if letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    normalized = str(name).strip().lower()
    for rank, group in enumerate(GROUPS):
        if normalized == group.lower():
            return rank
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    ticket = str(ticket).strip().upper()
    if len(ticket) != 6 or ticket[:2] != "VJ":
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")
    # Các ký tự còn lại phải là số
    if not ticket[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    group_rank(group)  # Kiểm tra nhóm hợp lệ
    row, letter = parse_seat(seat)

    for passenger in passengers:
        if passenger[0].upper() == ticket:
            raise ValueError(f"Hành khách đã check-in: {ticket}")

    normalized_seat = f"{row}{letter}"
    for passenger in passengers:
        if passenger[2].upper() == normalized_seat:
            raise ValueError(f"Ghế {normalized_seat} đã có người")

    # Đưa nhóm về đúng kiểu viết chuẩn
    normalized_group = ""
    for i in range(len(GROUPS)):
        if str(group).strip().lower() == GROUPS[i].lower():
            normalized_group = GROUPS[i]
            break
    passengers.append([ticket, normalized_group, normalized_seat])
    return ticket


def should_go_before(first, second):
    """Trả True nếu first đứng trước second theo quy tắc lên máy bay."""
    first_row, first_letter = parse_seat(first[2])
    second_row, second_letter = parse_seat(second[2])

    first_rank = group_rank(first[1])
    second_rank = group_rank(second[1])

    if first_rank != second_rank:
        return first_rank < second_rank
    if first_row != second_row:
        return first_row > second_row
    return first_letter < second_letter


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    rows = [passenger[:] for passenger in passengers]

    # Insertion sort: chèn từng hành khách vào đúng vị trí trong danh sách đã xếp
    for i in range(1, len(rows)):
        key = rows[i]
        j = i - 1

        while j >= 0 and should_go_before(key, rows[j]):
            rows[j + 1] = rows[j]  # Dịch khách sang phải
            j = j - 1
        rows[j + 1] = key
    return rows


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    text = str(k_text).strip()
    if not text.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    k = int(text)
    if k < 1 or k > len(passengers):
        raise ValueError(f"Số khách phải từ 1 đến {len(passengers)}")
    ordered = boarding_order(passengers)
    tickets = []
    for passenger in ordered[:k]:
        tickets.append(passenger[0])
        passengers[:] = [p for p in passengers if p[0].upper() != passenger[0].upper()]
    return tickets
