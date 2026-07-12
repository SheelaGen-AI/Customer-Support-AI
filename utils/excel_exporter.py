from openpyxl import Workbook
from openpyxl.styles import Font


def create_excel(data, filename):

    workbook = Workbook()

    sheet = workbook.active

    sheet.title = "Customer Support Logs"

    headers = [
        "Date & Time",
        "Customer Question",
        "AI Response",
        "Agent"
    ]

    # Header Row
    for col, header in enumerate(headers, start=1):

        cell = sheet.cell(row=1, column=col)

        cell.value = header

        cell.font = Font(bold=True)

    # Data Rows
    row_num = 2

    for row in data:

        for col_num, value in enumerate(row, start=1):

            sheet.cell(
                row=row_num,
                column=col_num
            ).value = value

        row_num += 1

    workbook.save(filename)