# -*- coding: utf-8 -*-

"""
***************************************************************************
    __main__
    ---------------------
    Date                 : August 2017
    Copyright            : (C) 2017 by Benjamin Jakimow
    Email                : benjamin.jakimow@geo.hu-berlin.de
***************************************************************************
*                                                                         *
*   This program is free software; you can redistribute it and/or modify  *
*   it under the terms of the GNU General Public License as published by  *
*   the Free Software Foundation; either version 2 of the License, or     *
*   (at your option) any later version.                                   *
*                                                                         *
**************************************************************************
"""
import argparse
import site
from pathlib import Path

from qgis.PyQt.QtWidgets import QApplication
from qgis.core import QgsProject, QgsApplication, QgsRasterLayer

site.addsitedir(str(Path(__file__).parents[1]))


def exitAll(*args):
    print('## Close all windows')
    QApplication.closeAllWindows()
    QApplication.processEvents()
    print('## Quit QgsApplication')
    QgsApplication.quit()
    print('## QgsApplication down')
    # sys.exit(0)


def run(
    debug: bool = False,
    sources: list = None,
    load_core_apps=False,
    load_other_apps=False,
    load_example_data: bool = False,
    ui_theme: str = None,
):
    """
    Starts the EnMAP-Box GUI.
    """
    qgs_app = QgsApplication.instance()
    if not isinstance(qgs_app, QgsApplication):
        qAppExists = False
        from enmapbox.testing import start_app
        qgs_app = start_app()
    else:
        qAppExists = True

    if ui_theme:
        qgs_app.setUITheme(ui_theme)

    from enmapbox import initAll
    initAll()
    from enmapbox.gui.enmapboxgui import EnMAPBox
    enmapBox = EnMAPBox(load_core_apps=load_core_apps, load_other_apps=load_other_apps)
    enmapBox.run()
    print('## EnMAP-Box started')
    if load_example_data:
        enmapBox.loadExampleData()
    if sources:
        from enmapbox.gui.datasources.datasources import SpatialDataSource

        layers = []
        for source in enmapBox.addSources(sources):
            if isinstance(source, SpatialDataSource):
                layer = source.asMapLayer(enmapBox.project())
                if layer is not None and layer.isValid() and layer.isSpatial():
                    layers.append(layer)

        if layers:
            # Keep vectors visible above opaque rasters.
            layers.sort(key=lambda layer: isinstance(layer, QgsRasterLayer))
            enmapBox.createMapDock().addLayers(layers)

    if not qAppExists:
        print('Execute QgsApplication')
        # enmapBox.sigClosed.connect(exitAll)
        exit_code = QgsApplication.instance().exec()
        QgsProject.instance().removeAllMapLayers()
        return exit_code
    else:
        return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description='Start the EnMAP-Box')
    parser.add_argument('-d', '--debug', required=False, help='Debug mode with more outputs', action='store_true')
    # parser.add_argument('-x', '--no_exec', required=False, help='Close EnMAP-Box if QApplication is not existent',
    #                    action='store_true')
    parser.add_argument('-c', '--core', required=False, help='Load core GUI only', action='store_true')
    parser.add_argument('-e', '--exampledata', required=False, help='Load example data', action='store_true')
    parser.add_argument(
        '--uitheme', required=False,
        help="Set UI theme, e.g. 'Night Mapping', 'Blend of Gray', 'default'. "
             "Run QgsApplication.uiThemes().keys() to explore available themes."
    )
    parser.add_argument('sources', nargs='*', help='Data sources to load together in a new map if spatial')
    args = parser.parse_args(argv)

    return run(debug=args.debug, sources=args.sources, load_core_apps=not args.core, load_other_apps=not args.core,
               load_example_data=args.exampledata, ui_theme=args.uitheme)


if __name__ == '__main__':
    main()
