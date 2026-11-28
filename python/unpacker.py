import os 
import base64

DEBUG = os.getenv('debug') or 2

extracted = 'file.zip'
encrypted = 'large_4k_mag.jpg'


def debug(log: str, level: int = 1):
    global DEBUG

    if int(DEBUG) == level:
        print(f'{log}')


def decoder(data: bytes) -> bytes:
    debug(f'[decoder] :: {round(len(data) / 1024):,.0f} KB', level=2)
    debug(f'[decoder] :: done')
    return base64.b64decode(data)


def extractor(data: bytes) -> bytes:
    marker = b'MARKERMARKER'

    data = data.split(marker)
    data = data[1]

    return data


def main():
    encrypted_data = open(encrypted, 'rb').read()
    debug(f'[main] :: open :: {encrypted=}', level=2)

    extract = extractor(encrypted_data)
    ready = decoder(extract)

    with open(extracted, 'wb') as file:
        file.write(ready)
        debug(f'[main] :: open :: {extracted} :: {file.tell() / 1024:,.2f} KB', level=2)
        debug(f'[main] :: write :: done')

    debug(f'[main] :: done')


main()
