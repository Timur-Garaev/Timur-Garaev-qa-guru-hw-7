import os.path
from zipfile import ZipFile
from pypdf import PdfReader
from openpyxl import load_workbook
from xlrd import open_workbook
import csv


from path_config import RESOURCES_DIR


def test_csv_file(file_packaging):
    with ZipFile(os.path.join(RESOURCES_DIR, "test.zip"), 'r') as zipfile:
        with zipfile.open("file_example_XLSX_50.csv") as csv_file:
            content = csv_file.read().decode('utf-8-sig') # читаем содержимое файла и декодируем его если в файле есть символы не из английского алфавита
            csvreader = list(csv.reader(content.splitlines()))  # читаем содержимое файла и преобразуем его в список
            first_row = csvreader[0]
            first_row_split = first_row[0].split(';')
            assert 'First Name' in first_row_split


def test_pdf_file(file_packaging):
    with ZipFile(os.path.join(RESOURCES_DIR, 'test.zip'), 'r') as zipfile:
        with zipfile.open('Python Testing with Pytest (Brian Okken).pdf', 'r') as pdf_file:
            reader = PdfReader(pdf_file)
            number_of_pages = len(reader.pages)
            assert number_of_pages == 256

            second_page = reader.pages[1]
            second_page_text = second_page.extract_text()
            assert 'Python Testing with pytest' in second_page_text

            last_page = reader.pages[-1]
            last_page_text = last_page.extract_text()
            assert 'Mathematics is beautiful' in last_page_text


def test_xlsx_file(file_packaging):
    with ZipFile(os.path.join(RESOURCES_DIR, 'test.zip')) as zipfile:
        with zipfile.open('file_example_XLSX_50.xlsx') as xlsx_file:
            workbook = load_workbook(xlsx_file)
            sheet = workbook.active
            cell_value = sheet.cell(row=1, column=2).value
            assert cell_value == 'First Name'


def test_xls_file(file_packaging):
    with ZipFile(os.path.join(RESOURCES_DIR, 'test.zip')) as zipfile:
        with zipfile.open('file_example_XLS_50.xls') as xls_file:
            # Читаем байты и передаем в file_contents
            file_content = xls_file.read()
            workbook = open_workbook(file_contents=file_content)

            # Пример тестов
            sheet = workbook.sheet_by_index(0)
            assert sheet.nrows >= 50  # Проверяем количество строк
            assert sheet.ncols >= 8  # Проверяем количество колонок

            # Проверяем заголовки
            expected_headers = [0, 'First Name', 'Last Name', 'Gender', 'Country', 'Age', 'Date', 'Id']
            actual_headers = [sheet.cell_value(0, col) for col in range(sheet.ncols)]
            assert actual_headers == expected_headers


def test_txt_file(file_packaging):
    with ZipFile(os.path.join(RESOURCES_DIR, 'test.zip')) as zipfile:
        with zipfile.open('test.txt') as txt_file:
            content=txt_file.read().decode('utf-8')
            assert 'document' in content