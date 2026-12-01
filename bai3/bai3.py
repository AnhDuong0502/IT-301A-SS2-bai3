
def parse_hour(text):
    cleaned = text.strip()

    if len(cleaned) != 5:
        return None

    if cleaned[2] != ":":
        return None

    hour_part = cleaned[:2]
    minute_part = cleaned[3:]

    if not hour_part.isdigit() or not minute_part.isdigit():
        return None

    hour = int(hour_part)
    minute = int(minute_part)

    if hour < 0 or hour > 23:
        return None

    if minute < 0 or minute > 59:
        return None

    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for text in times:
        hour = parse_hour(text)

        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    if sum(counts) == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    peak_hour = 0
    max_count = 0

    for hour in range(24):
        if counts[hour] > max_count:
            max_count = counts[hour]
            peak_hour = hour

    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - "
        f"{peak_hour:02d}:59 ({max_count} đơn). "
        f"Bỏ qua {invalid_count} dòng lỗi."
    )


if __name__ == "__main__":

    times = [
        "20:15", " 09:05 ", "20:47", "13:30",
        "24:10", "21:02", "20:30", "07:60",
        "9:05", "ab:cd", ""
    ]

    print(
        'parse_hour(" 09:05 "):',
        parse_hour(" 09:05 "),
        '| parse_hour("24:10"):',
        parse_hour("24:10")
    )

    counts, invalid_count = count_by_hour(times)

    print(
        "Số đơn lúc 20 giờ:",
        counts[20],
        "| số dòng lỗi:",
        invalid_count
    )

    print(peak_hour_message(times))

    print(
        peak_hour_message(
            ["13:10", "08:00", "13:55", "08:30"]
        )
    )

    print(
        peak_hour_message(
            ["00:10", "00:30", "08:15", "09:20"]
        )
    )

    print(
        peak_hour_message(
            ["24:10", "07:60"]
        )
    )

    print(peak_hour_message([]))
