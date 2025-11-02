import os.path
from zipfile import ZipFile
from path_config import TMP_DIR, RESOURCES_DIR
import pytest

@pytest.fixture(scope='module')

def file_packaging():

    if not os.path.exists(RESOURCES_DIR):  # проверяем существует ли папка
        os.mkdir(RESOURCES_DIR)  # создаем папку если её нет

    with ZipFile(os.path.join(RESOURCES_DIR, 'test.zip'), "w") as testzip:
        for file in os.listdir(TMP_DIR):
            testzip.write(os.path.join(TMP_DIR, file), arcname=file)
            print(f'Файл {file} добавлен в архив')

    yield

    os.remove(os.path.join(RESOURCES_DIR, 'test.zip'))   # 'это необязательно(так как архив все равно перезатирается в фикстуре) . в качестве эксперимента написал
