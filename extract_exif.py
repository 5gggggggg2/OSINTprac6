from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
from pathlib import Path
from pillow_heif import register_heif_opener
register_heif_opener()


def dms_to_decimal(dms, ref):
    d, m, s = dms
    deg = float(d) + float(m) / 60 + float(s) / 3600
    if ref in ('S', 'W'):
        deg = -deg
    return deg

def extract_exif(path):
    img = Image.open(path)
    exif = img.getexif()

    result = {'файл': path.name}
    # ключевые технические поля для таблицы отчёта
    for tag_id, value in exif.items():
        tag = TAGS.get(tag_id, tag_id)
        if tag in ('Make', 'Model', 'DateTime', 'DateTimeOriginal',
                   'Software'):
            result[tag] = str(value)

    # экспозиционные параметры лежат в EXIF IFD (тег 0x8769)
    exif_ifd = exif.get_ifd(0x8769)
    exp_map = {'ExposureTime': 'выдержка', 'FNumber': 'диафрагма',
               'ISOSpeedRatings': 'ISO'}
    for src, dst in exp_map.items():
        for k, v in exif_ifd.items():
            if TAGS.get(k, k) == src:
                result[dst] = str(v)

    # GPS IFD — отдельный блок (тег 0x8825), разворачиваем в читаемые поля
    gps = exif.get_ifd(0x8825)
    gps_readable = {GPSTAGS.get(k, k): v for k, v in gps.items()}
    result['GPS_теги'] = gps_readable if gps_readable else None

    if 'GPSLatitude' in gps_readable:
        result['широта'] = round(dms_to_decimal(
            gps_readable['GPSLatitude'],
            gps_readable.get('GPSLatitudeRef', 'N')), 6)
        result['долгота'] = round(dms_to_decimal(
            gps_readable['GPSLongitude'],
            gps_readable.get('GPSLongitudeRef', 'E')), 6)
    return result

if __name__ == '__main__':
    for p in sorted(Path('test_data/images').glob('*.jpg')):
        print('-' * 60)
        for k, v in extract_exif(p).items():
            print(f'{k}: {v}')
