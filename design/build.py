"""Build the GitHub banner from local files. Requires Python 3 only."""
from base64 import b64encode
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent


def data_url(filename):
    asset = HERE / filename
    encoded = b64encode(asset.read_bytes()).decode('ascii')
    return f"data:image/{asset.suffix[1:]};base64,{encoded}"


def main():
    source = (HERE / 'banner.svg.in').read_text(encoding='utf-8')
    banner = source.replace('@portrait@', data_url('esteban.webp'))
    banner = banner.replace('@logo@', data_url('dolphin.png'))
    for layout, width in [('profile', 1200), ('mobile', 955)]:
        svg = banner.replace('@layout@', layout).replace('@width@', str(width))
        ElementTree.fromstring(svg)
        (HERE.parent / 'assets' / f'{layout}.svg').write_bytes(svg.encode('utf-8'))


if __name__ == '__main__':
    main()
