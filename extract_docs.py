from pathlib import Path
from docx import Document
from pypdf import PdfReader

def docx_props(path):
    props = Document(path).core_properties
    return {
        'файл': path.name,
        'author': props.author,
        'last_modified_by': props.last_modified_by,
        'created': str(props.created),
        'modified': str(props.modified),
        'revision': props.revision,
    }

def pdf_props(path):
    meta = PdfReader(path).metadata
    return {
        'файл': path.name,
        'author': meta.get('/Author'),
        'creator (ПО)': meta.get('/Creator'),
        'producer (PDF-кодировщик)': meta.get('/Producer'),
        'created': str(meta.get('/CreationDate')),
        'modified': str(meta.get('/ModDate')),
    }

print('DOCX:')
for p in sorted(Path('test_data/docs').glob('*.docx')):
    # временные файлы-блокировки Word (~$...) не являются ZIP-архивами
    if p.name.startswith('~$'):
        print(f'{p.name}: временный файл-блокировка Word, пропущен')
        print('-' * 60)
        continue
    try:
        for k, v in docx_props(p).items():
            print(f'{k}: {v}')
    except Exception as e:
        print(f'{p.name}: ОШИБКА ЧТЕНИЯ — {type(e).__name__}: {e}')
    print('-' * 60)

print('PDF:')
for p in sorted(Path('test_data/docs').glob('*.pdf')):
    try:
        for k, v in pdf_props(p).items():
            print(f'{k}: {v}')
    except Exception as e:
        print(f'{p.name}: ОШИБКА ЧТЕНИЯ — {type(e).__name__}: {e}')
    print('-' * 60)
