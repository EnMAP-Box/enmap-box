"""
Updates the version number in artwork/splashscreen.svg (master) -> enmapbox/gui/splashscreen/splashscreen.png (output)
Requires that Inkscape (https://inkscape.org) is installed an can be used from shell
Does not update the version number in splashscreen.svg (!), but create a temporary svg only.
"""
import argparse
import configparser
import os
import re
import shutil
import subprocess  # nosec B404 # we need inkscape to properly create the splashscreen
import xml.etree.ElementTree as ET  # nosec B405 # we need ElementTree with register_namespace to modify the svg
from pathlib import Path
from typing import Match, Union

from qgis.PyQt.QtGui import QImage, QPainter
from qgis.PyQt.QtSvg import QSvgRenderer
from qgis.testing import start_app

DIR_REPO = Path(__file__).parents[1]
PATH_CONFIG_FILE = DIR_REPO / 'tox.ini'
PATH_SVG = DIR_REPO / 'artwork' / 'splashscreen.svg'
PATH_PNG = DIR_REPO / 'enmapbox' / 'gui' / 'splashscreen' / 'splashscreen.png'
ENV_INKSCAPE_BIN = 'INKSCAPE_BIN'


def svg_to_png(svg_path, png_path):
    """Convert SVG file to PNG"""

    start_app()

    # Get the native size of the SVG from the renderer
    renderer = QSvgRenderer(str(svg_path))
    default_size = renderer.defaultSize()
    width = default_size.width()
    height = default_size.height()

    # Create image with SVG's native size
    image = QImage(width, height, QImage.Format.Format_ARGB32)
    image.fill(0)  # Transparent background
    painter = QPainter(image)
    renderer.render(painter)
    image.save(str(png_path), "PNG")
    painter.end()


def inkscapeBin() -> Path:
    """
    Searches for the Inkscape binary
    """
    if ENV_INKSCAPE_BIN in os.environ:
        path = os.environ[ENV_INKSCAPE_BIN]
    else:
        path = shutil.which('inkscape')

    if isinstance(path, str):
        path = Path(path)

    if path is None or not path.is_file():
        raise FileNotFoundError(f'Could not find inkscape executable. '
                                f'Set {ENV_INKSCAPE_BIN}=<path to inkscape binary>')
    return path


def update_splashscreen(version: str | None = None,
                        pure: bool = False,
                        path_png: Union[str, Path, None] = None,
                        path_svg: Union[str, Path, None] = None,
                        keep_tmp: bool = False,
                        experimental: bool = False,
                        use_inkscape: bool = False,
                        ):
    """
    Updates the splashscreen png file from the svg file.
    """
    if path_svg:
        path_svg = Path(path_svg)
    else:
        path_svg = PATH_SVG

    if not path_svg.is_file():
        raise FileNotFoundError(f'Could not find splashscreen svg file "{path_svg}"')

    if path_png:
        path_png = Path(path_png)
    else:
        path_png = PATH_PNG

    if version is None:
        if not PATH_CONFIG_FILE.is_file():
            raise FileNotFoundError(f'Could not find config file "{PATH_CONFIG_FILE}"')
        config = configparser.ConfigParser()
        config.read(PATH_CONFIG_FILE)
        version = config['enmapbox:metadata']['version']

    rxVersion = re.compile(r'(?P<major>\d+)\.(?P<minor>\d+)(?P<rest>.*)')

    match = rxVersion.match(version)
    if not isinstance(match, Match):
        raise ValueError(f'Could not parse version string "{version}"')

    txt_major = match.group('major')
    txt_minor = match.group('minor')

    with open(path_svg, encoding='utf-8') as f:
        tree = ET.parse(f)  # nosec B314
    root = tree.getroot()

    namespaces = {'inkscape': "http://www.inkscape.org/namespaces/inkscape",
                  'sodipodi': "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd",
                  'svg': "http://www.w3.org/2000/svg",
                  'xlink': "http://www.w3.org/1999/xlink"
                  }

    for prefix, namespace in namespaces.items():
        ET.register_namespace(prefix, namespace)

    # set version number
    node_major = root.find(".//*[@inkscape:label='maj_version']/*", namespaces)
    node_minor = root.find(".//*[@inkscape:label='min_version']/*", namespaces)
    if not isinstance(node_major, ET.Element):
        raise AssertionError('SVG misses tspan element below inkscape:label = "maj_version"')
    if not isinstance(node_minor, ET.Element):
        raise AssertionError('SVG misses tspan element below inkscape:label = "min_version"')

    node_major.text = txt_major
    node_minor.text = txt_minor

    if pure:
        # disable lower bar
        node_bar = root.find(".//*[@inkscape:label='LowerBar']", namespaces)
        node_bar.attrib['style'] = 'display:none'

    if not experimental:
        # disable lower bar
        node_bar = root.find(".//*[@inkscape:label='Experimental']", namespaces)
        node_bar.attrib['style'] = 'display:none'

    PATH_EXPORT_TMP = path_svg.parent / 'splashscreen_tmp.svg'

    # PATH_EXPORT = PATH_SVG
    tree.write(PATH_EXPORT_TMP, encoding='utf8')

    # # Fix base64 data URIs that get corrupted by XML escaping
    # # Read the file and restore &#10; entities that got escaped to &amp;#10;
    # with open(PATH_EXPORT_TMP, 'r', encoding='utf-8') as f:
    #     tmp_content = f.read()
    #
    # # Restore base64 data URIs - fix the XML entity encoding
    # tmp_content = tmp_content.replace('&amp;#10;', '&#10;')
    # tmp_content = tmp_content.replace('&amp;#13;', '&#13;')
    #
    # with open(PATH_EXPORT_TMP, 'w', encoding='utf-8') as f:
    #     f.write(tmp_content)

    if use_inkscape:
        PATH_INKSCAPE = inkscapeBin()
        # see https://inkscape.org/doc/inkscape-man.html
        cmd = [
            #  'inkscape',
            f'{PATH_INKSCAPE}',
            '--export-type=png',
            '--export-area-page',
            f'--export-filename={path_png}',
            f'{PATH_EXPORT_TMP}'
        ]

        print('Run:\n' + ' '.join(cmd))
        print('to export the svg as png with Inkscape (https://inkscape.org)')
        # we use nosec B603 here because we need inkscape exe from command line
        subprocess.run(cmd, check=True)  # nosec B603 # we need inkscape from command line
    else:
        svg_to_png(PATH_EXPORT_TMP, path_png)
    if not keep_tmp:
        os.remove(PATH_EXPORT_TMP)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Update the EnMAP-Box splashscreen.',
                                     formatter_class=argparse.RawTextHelpFormatter)
    parser.add_argument('-v', '--version',
                        required=False,
                        default=None,
                        help='A version string with major and minor version, like "3.12". '
                             'Defaults to the version in tox.ini')

    parser.add_argument('-p', '--pure',
                        required=False,
                        default=False,
                        action='store_true',
                        help='Pure splashscreen, without the lower bar to show the loading status.')

    parser.add_argument('-e', '--experimental',
                        required=False,
                        default=False,
                        action='store_true',
                        help='Show the experimental hint within the splashscreen.')

    parser.add_argument('--svg',
                        required=False,
                        default=PATH_SVG,
                        help=f'Path of SVG master file. Defaults to {PATH_SVG}')

    parser.add_argument('--png',
                        required=False,
                        default=PATH_PNG,
                        help=f'Path of PNG file to create. Defaults to {PATH_PNG}')

    parser.add_argument('-t', '--keep-tmp',
                        required=False,
                        default=False,
                        action='store_true',
                        help='Keep the temporary SVG file (splashscreen_tmp.svg) and do not delete it.')

    parser.add_argument('--use-inkscape',
                        required=False,
                        default=False,
                        action='store_true',
                        help='Use Inkscape to export the PNG file instead of Qt SVG. '
                             'May need that the Inkscape executable is specified with INKSCAPE_BIN')

    args = parser.parse_args()
    update_splashscreen(version=args.version,
                        pure=args.pure,
                        path_png=args.png, path_svg=args.svg,
                        keep_tmp=args.keep_tmp,
                        experimental=args.experimental,
                        use_inkscape=args.use_inkscape)
    exit(0)
