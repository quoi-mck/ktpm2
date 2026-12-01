import json
from openpyxl import Workbook

# Đọc kết quả test
with open("test-output/result.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Tạo Excel
wb = Workbook()
ws = wb.active
ws.title = "Test Results"

# Tiêu đề
ws.append(["STT", "Test Case", "Kết quả"])

# Thêm từng Test Case
for i, test in enumerate(data.get("tests", []), start=1):
    ws.append([
        i,
        test.get("nodeid", ""),
        test.get("outcome", "").upper()
    ])

# Thống kê
summary = data.get("summary", {})

ws.append([])
ws.append(["THỐNG KÊ", "SỐ LƯỢNG"])
ws.append(["Tổng Test Case", summary.get("total", 0)])
ws.append(["Passed", summary.get("passed", 0)])
ws.append(["Failed", summary.get("failed", 0)])
ws.append(["Error", summary.get("error", 0)])

# Độ rộng cột
ws.column_dimensions["A"].width = 20
ws.column_dimensions["B"].width = 65
ws.column_dimensions["C"].width = 20

# Lưu Excel
output = "test-output/Test_Result.xlsx"
wb.save(output)

print(f"Đã tạo file Excel: {output}")