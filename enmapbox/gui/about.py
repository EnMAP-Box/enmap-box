#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
***************************************************************************
    about
    ---------------------
    Date                 : September 2017
    Copyright            : (C) 2017 by Benjamin Jakimow
    Email                : benjamin.jakimow@geo.hu-berlin.de
***************************************************************************
*                                                                         *
*   This program is free software; you can redistribute it and/or modify  *
*   it under the terms of the GNU General Public License as published by  *
*   the Free Software Foundation; either version 2 of the License, or     *
*   (at your option) any later version.                                   *
*                                                                         *
***************************************************************************
"""
import re
import webbrowser
from pathlib import Path
from typing import Union

from qgis.PyQt.QtCore import Qt, QUrl
from qgis.PyQt.QtGui import QPixmap, QPalette, QColor
from qgis.PyQt.QtWidgets import QDialog, QTextBrowser
from qgis.core import Qgis

from enmapbox import DIR_REPO, REPOSITORY
from enmapbox.gui.utils import loadUi


def anchorClicked(url: QUrl):
    """Opens a URL in local browser / mail client"""
    webbrowser.open(url.url())


class AboutDialog(QDialog):
    def __init__(self, *args, **kwds):
        """Constructor."""
        super().__init__(*args, **kwds)
        from enmapbox import DIR_UIFILES
        loadUi(Path(DIR_UIFILES) / 'aboutdialog.ui', self)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.tbAbout: QTextBrowser
        self.tbLicense: QTextBrowser
        self.tbCredits: QTextBrowser
        self.tbContributors: QTextBrowser
        self.tbChanges: QTextBrowser

        path_logo_enmapbox = Path(DIR_UIFILES) / 'logo/logo_enmapbox.svg'
        path_logo_funding = Path(DIR_UIFILES) / 'logo/logos_aboutdialog.svg'
        self.labelLogo.setPixmap(QPixmap(str(path_logo_enmapbox)))
        self.labelFunding.setPixmap(QPixmap(str(path_logo_funding)))
        # path_logo = Path(DIR_UIFILES) / 'logo/logo_enmapbox.png'
        # self.labelLogo.setPixmap(QPixmap(path_logo.as_posix()))

        for tb in [self.tbAbout, self.tbLicense, self.tbCredits, self.tbContributors, self.tbChanges]:
            tb: QTextBrowser
            tb.setOpenLinks(False)
            tb.setOpenExternalLinks(False)

        self.tbAbout.anchorClicked.connect(anchorClicked)
        self.tbLicense.anchorClicked.connect(anchorClicked)
        self.tbCredits.anchorClicked.connect(anchorClicked)
        self.tbContributors.anchorClicked.connect(anchorClicked)
        self.tbChanges.anchorClicked.connect(anchorClicked)

        self.mTitle = self.windowTitle()
        self.listWidget.currentItemChanged.connect(lambda: self.setAboutTitle())
        self.setAboutTitle()

        # Determine the standard background color from the text browser palette
        # colors = [
        #     self.tbAbout.palette().color(QPalette.ColorGroup.Active, QPalette.ColorRole.Text),
        #     self.tbAbout.palette().color(QPalette.ColorRole.Window),
        #     self.tbAbout.palette().color(QPalette.ColorRole.WindowText),
        #     self.tbAbout.palette().color(QPalette.ColorRole.Text),
        # ]
        # c = max(colors, key=lambda x: x.getHsv()[2])

        c = self.palette().color(QPalette.ColorRole.Window)
        # Check if background needs white color:
        # - If the standard background is not a grey color (red, green, blue have same value)
        # - OR if the grey color components have a value below 150
        r, g, b, a = c.getRgb()
        is_grey = (r == g == b)
        grey_value_below_150 = (r < 150 and g < 150 and b < 150)

        if not is_grey or grey_value_below_150:
            white_color = QColor(Qt.GlobalColor.white)
            self.frameLogos.setStyleSheet(f'background-color: {white_color.name()};')
        else:
            self.frameLogos.setStyleSheet(f'background-color: {c.name()};')

        # self.tbVersion.setVisible(False)

        def loadChangelogMD(p: Union[str, Path]) -> str:  # see issue #990
            with open(p, 'r', encoding='utf-8') as f:
                md = f.read()

                # skip start comment
                rxComments = re.compile(r'^.*(?=# CHANGELOG)', re.DOTALL)
                md = rxComments.sub('', md)

                # skip details lines
                rxDetails = re.compile(r'</?details.*')
                md = rxDetails.sub('', md)

            # md = [l for l in md if 'details>' not in l]
            return ''.join(md)

        def loadMD(p: Union[str, Path]) -> str:
            p = Path(p)
            if p.is_file() and p.name.endswith('.md'):
                with open(p, 'r', encoding='utf-8') as f:
                    md = f.read()
            else:
                md = f'Unable to load "{p}"'
            return md

        r = Path(DIR_REPO)

        # self.labelAboutText.setText(f'<html><head/><body>{ABOUT}</body></html>')
        from enmapbox import __version__
        __version_sha__ = '2e0358ef1bdae40ef89a73db13509c63208fc270'
        about_text = f'Version {__version__}'
        if len(__version_sha__) > 10:
            code_url = f'{REPOSITORY.replace(".git", "")}/commit/{__version_sha__}'
            about_text += f'\n\nCode <a href="{code_url}">{__version_sha__[0:11]}</a>'
        about_text += f'\n\nQGIS {Qgis.version()}'
        # self.tbVersion.setMarkdown(about_text)

        self.tbAbout.setMarkdown(about_text + '\n\n---\n\n' + loadMD(r / 'ABOUT.md'))
        self.tbLicense.setMarkdown(loadMD(r / 'LICENSE.md'))
        self.tbCredits.setMarkdown(loadMD(r / 'CREDITS.md'))
        self.tbContributors.setMarkdown(loadMD(r / 'CONTRIBUTORS.md'))
        self.tbChanges.setMarkdown(loadChangelogMD(r / 'CHANGELOG.md'))

    def setAboutTitle(self, suffix: str = None):
        """
        Sets the dialog title
        """
        item = self.listWidget.currentItem()

        if item:
            title = '{} | {}'.format(self.mTitle, item.text())
        else:
            title = self.mTitle
        if suffix:
            title += ' ' + suffix
        self.setWindowTitle(title)


if __name__ == '__main__':
    from enmapbox.testing import start_app

    app = start_app()
    d = AboutDialog()
    d.show()
    app.exec()
