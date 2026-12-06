import exifread
from pathlib import Path

for p in sorted(Path('test_data/images').glob('*.jpg')):
    with open(p, 'rb') as f:
        tags = exifread.process_file(f, details=False)
    gps = {k: str(v) for k, v in tags.items() if k.startswith('GPS')}
    print('-' * 60)
    print(p.name)
    if gps:
        for k, v in sorted(gps.items()):
            print(f'{k}: {v}')
    else:
        print('GPS-тегов нет')
