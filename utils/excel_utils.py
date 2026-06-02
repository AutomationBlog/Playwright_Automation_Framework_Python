import openpyxl

def read_excel_data(file_path: str, sheet_name: str) -> list:
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    for row in range(2, sheet.max_row + 1):
        row_data = []
        for col in range(1, sheet.max_column + 1):
            row_data.append(sheet.cell(row=row, column=col).value)
        data.append(row_data)
    return data
