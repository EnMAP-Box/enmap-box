# -*- coding: utf-8 -*-
# noinspection PyPep8Naming
"""
***************************************************************************
    dockmanager.py
    ---------------------
    Date                 : August 2017
    Copyright            : (C) 2017 by Benjamin Jakimow
    Email                : benjamin.jakimow@geo.hu-berlin.de
***************************************************************************
*                                                                         *
*   This program is free software; you can redistribute it and/or modify  *
*   it under the terms of the GNU General Public License as published by  *
*   the Free Software Foundation; either version 3 of the License, or     *
*   (at your option) any later version.                                   *
*                                                                         *
***************************************************************************
"""
import logging
import os
import re
import sys
import time
from os.path import basename, dirname
from typing import Optional, List, Dict, Union, Any

from qgis.PyQt.QtCore import QSize
from qgis.PyQt.QtCore import Qt, QMimeData, QModelIndex, QObject, QTimer, pyqtSignal, QEvent, \
    QSortFilterProxyModel, QCoreApplication
from qgis.PyQt.QtGui import QColor
from qgis.PyQt.QtGui import QIcon, QDragEnterEvent, QDragMoveEvent, QDropEvent, QDragLeaveEvent
from qgis.PyQt.QtWidgets import QHeaderView, QMenu, QAbstractItemView, QApplication, QWidget, QToolButton, QAction
from qgis.PyQt.QtXml import QDomDocument, QDomElement
from qgis.core import Qgis, QgsCoordinateReferenceSystem, QgsMapLayer, QgsVectorLayer, QgsRasterLayer, \
    QgsProject, QgsReadWriteContext, \
    QgsLayerTreeLayer, QgsLayerTreeNode, QgsLayerTreeGroup, \
    QgsLayerTreeModelLegendNode, QgsLayerTree, QgsLayerTreeModel, QgsLayerTreeUtils, \
    QgsPalettedRasterRenderer
from qgis.gui import QgsLayerTreeProxyModel
from qgis.gui import QgsLayerTreeView, \
    QgsMapCanvas, QgsLayerTreeViewMenuProvider, QgsLayerTreeMapCanvasBridge, QgsDockWidget, QgsMessageBar

from enmapbox.enmapboxsettings import EnMAPBoxSettings
from enmapbox.gui.datasources.datasources import DataSource, ModelDataSource
from enmapbox.gui.datasources.manager import DataSourceManager
from enmapbox.gui.dataviews.attributetabledock import AttributeTableDock
from enmapbox.gui.dataviews.dockarea import DockArea
from enmapbox.gui.dataviews.docks import Dock
from enmapbox.gui.dataviews.mapdock import MapDock
from enmapbox.gui.dataviews.mimedatadock import MimeDataDock
from enmapbox.gui.dataviews.spectrallibrarydock import SpectralLibraryDock
from enmapbox.gui.dataviews.textdock import TextDock
from enmapbox.gui.dataviews.webviewdock import WebViewDock
from enmapbox.gui.mapcanvas import MapCanvas, KEY_LAST_CLICKED
from enmapbox.gui.mimedata import (
    MDF_QGIS_LAYERTREEMODELDATA, MDF_ENMAPBOX_LAYERTREEMODELDATA, QGIS_URILIST_MIMETYPE,
    MDF_TEXT_HTML, MDF_URILIST, MDF_TEXT_PLAIN, MDF_QGIS_LAYER_STYLE,
    extractMapLayers, containsMapLayers)
from enmapbox.gui.utils import enmapboxUiPath
from enmapbox.qgispluginsupport.qps.layerproperties import pasteStyleFromClipboard, pasteStyleToClipboard
from enmapbox.qgispluginsupport.qps.speclib.core import is_spectral_library
from enmapbox.qgispluginsupport.qps.speclib.gui.spectrallibraryplotmodelitems import ProfileVisualizationGroup
from enmapbox.qgispluginsupport.qps.speclib.gui.spectrallibrarywidget import SpectralLibraryWidget
from enmapbox.qgispluginsupport.qps.utils import loadUi, SpatialExtent
from enmapboxprocessing.utils import Utils

logger = logging.getLogger(__name__)


class LayerTreeNode(QgsLayerTree):
    sigIconChanged = pyqtSignal()
    sigValueChanged = pyqtSignal(QObject)
    sigRemoveMe = pyqtSignal()

    def __init__(self, name: str, value=None, checked=Qt.CheckState.Unchecked, tooltip=None, icon=None):
        # QObject.__init__(self)
        super(LayerTreeNode, self).__init__()
        # assert name is not None and len(str(name)) > 0

        # self.mParent = None
        self.mModel: Optional[QgsLayerTreeModel] = None
        self.mTooltip: Optional[str] = None
        self.mValue = None
        self.mIcon: Optional[QIcon] = None

        self.setName(name)
        self.setValue(value)
        self.setExpanded(False)
        # self.setVisible(False)
        self.setTooltip(tooltip)
        self.setIcon(icon)

        # if parent is not None:
        #    parent.addChildNode(self)
        #    if isinstance(parent, LayerTreeNode):
        #        self.sigValueChanged.connect(parent.sigValueChanged)

    def dump(self, *args, **kwargs) -> str:

        d = super(LayerTreeNode, self).dump()
        d += '{}:"{}":"{}"\n'.format(self.__class__.__name__, self.name(), self.value())
        return d

    def _removeSubNode(self, node):
        if node in self.children():
            self.takeChild(node)
        return None

    def fetchCount(self):
        return 0

    def fetchNext(self):
        pass

    def setValue(self, value):
        self.mValue = value
        self.sigValueChanged.emit(self)

    def value(self):
        return self.mValue

    # def removeChildren(self, i0, cnt):
    #    self.removeChildrenPrivate(i0, cnt)
    #    self.updateVisibilityFromChildren()

    def setModel(self, model: QgsLayerTreeModel):
        self.mModel = model

    def model(self) -> QgsLayerTreeModel:
        return self.mModel

    def setTooltip(self, tooltip: str):
        self.mTooltip = tooltip

    def tooltip(self, default: str = ''):
        return self.mTooltip

    def setIcon(self, icon: Optional[QIcon]):
        self.mIcon = icon
        self.sigIconChanged.emit()

    def icon(self):
        return self.mIcon

    def populateContextMenu(self, menu: QMenu):
        """
        Allows adding QActions and QMenu's to a parent menu
        """
        pass

    @staticmethod
    def readXml(element):

        raise NotImplementedError()

        return None

    @staticmethod
    def attachCommonPropertiesFromXML(node, element):
        if 'tree-node' not in element.tagName():
            raise ValueError('Invalid element tag')

        node.setName(element.attribute('name'))
        node.setExpanded(element.attribute('expanded') == '1')
        node.setVisible(QgsLayerTreeUtils.checkStateFromXml(element.attribute("checked")))
        node.readCommonXml(element)

    def writeXML(self, parentElement: QDomElement):

        doc = parentElement.ownerDocument()
        elem = doc.createElement('tree-node')

        elem.setAttribute('name', self.name())
        elem.setAttribute('expanded', '1' if self.isExpanded() else '0')
        elem.setAttribute('checked', QgsLayerTreeUtils.checkStateToXml(Qt.CheckState.Checked))

        # custom properties
        self.writeCommonXml(elem)

        for node in self.children():
            node.writeXML(elem)
        parentElement.appendChild(elem)

    def dropMimeData(self):
        raise NotImplementedError()

    def __eq__(self, other):
        return id(self) == id(other)

    def __hash__(self):
        return hash(id(self))


class DockTreeNode(LayerTreeNode):
    """
    Base TreeNode to symbolise a Dock
    """
    sigDockUpdated = pyqtSignal()

    def __init__(self, dock: Dock):
        # self.dock = dock
        super().__init__('<dockname not available>')

        self.mIcon = QIcon(':/enmapbox/gui/ui/icons/viewlist_dock.svg')
        self.dock = dock
        self.setName(dock.title())
        self.dock.sigTitleChanged.connect(self.setName)
        self.mEnMAPBoxInstance = None

    def __repr__(self):
        return f'<{self.__class__.__name__} at {id(self)}>'

    def setEnMAPBoxInstance(self, enmapbox):
        from enmapbox.gui.enmapboxgui import EnMAPBox
        if isinstance(enmapbox, EnMAPBox):
            self.mEnMAPBoxInstance = enmapbox

    def enmapBoxInstance(self) -> Optional:
        return self.mEnMAPBoxInstance

    def writeXML(self, parentElement):
        elem = super(DockTreeNode, self).writeXML(parentElement)
        elem.setTagName('dock-tree-node')
        return elem

    def writeLayerTreeGroupXML(self, parentElement):
        QgsLayerTreeGroup.writeXML(self, parentElement)

        # return super(QgsLayerTreeNode,self).writeXml(parentElement)

    def mapLayers(self) -> List[QgsMapLayer]:
        """
        Returns the map layer related to this dock
        """
        nodes = [lt.layer() for lt in self.findLayers()]
        return [n for n in nodes if n is not None]


class TextDockTreeNode(DockTreeNode):
    def __init__(self, dock: TextDock):
        super(TextDockTreeNode, self).__init__(dock)
        self.setIcon(QIcon(':/enmapbox/gui/ui/icons/viewlist_dock.svg'))

        self.fileNode = LayerTreeNode('File')
        dock.mTextDockWidget.sigSourceChanged.connect(self.setLinkedFile)
        self.setLinkedFile(dock.mTextDockWidget.mFile)
        self.addChildNode(self.fileNode)

    def setLinkedFile(self, path: str):
        self.fileNode.setName(f'File: {path}')
        self.fileNode.setValue(path)
        self.fileNode.setTooltip(path)


class AttributeTableDockTreeNode(DockTreeNode):
    def __init__(self, dock: AttributeTableDock):
        super(AttributeTableDockTreeNode, self).__init__(dock)
        self.setIcon(QIcon(r':/enmapbox/gui/ui/icons/viewlist_attributetabledock.svg'))

    def findLayerIds(self) -> List[str]:
        return [self.dock.attributeTableWidget.mLayer.id()]


class SpeclibDockTreeNode(DockTreeNode):
    def __init__(self, dock: SpectralLibraryDock):
        super().__init__(dock)

        self.setIcon(QIcon(':/enmapbox/gui/ui/icons/viewlist_spectrumdock.svg'))
        # self.mSpeclibWidget: SpectralLibraryWidget = None
        # self.profilesNode: LayerTreeNode = LayerTreeNode('Sources')
        # self.profilesNode.setIcon(QIcon(':/qps/ui/icons/profile.svg'))

        self.mPlotVisSettings = list()
        self.mViewNodes: Dict = dict()

        if slw := self.speclibWidget():
            slw.plotModel().rowsInserted.connect(self._onModelUpdated)
            slw.plotModel().rowsRemoved.connect(self._onModelUpdated)
            slw.plotModel().itemChanged.connect(self._onModelUpdated)
            self._onModelUpdated()
            # self.initNodes()
        # speclib = self.speclib()

    def speclibWidget(self) -> SpectralLibraryWidget:
        return self.dock.speclibWidget()

    def sourceLayers(self) -> List[QgsVectorLayer]:
        """
        Returns the layers which are currently used in the speclib widget's visualizations
        """
        return self.speclibWidget().plotModel().sourceLayers()

    def _onModelUpdated(self):

        slw = self.speclibWidget()
        if slw:
            model = slw.plotModel()
            visSettings = model.settingsMap().get('visualizations', [])

            # bc = QColor(self.plotControl().generalSettings().backgroundColor())

            if visSettings != self.mPlotVisSettings:
                self.removeAllChildren()
                nodes = []
                for vis in model.visualizations():
                    ps = vis.plotStyle()
                    icon = QIcon(ps.createPixmap(QSize(24, 24), hline=True))
                    if False:
                        n = LayerTreeNode(vis.text(), icon=icon)
                        n.setValue({'vis_id': id(vis)})
                        n.setItemVisibilityChecked(vis.isVisible())
                    else:
                        n = SpeclibProfileVisualizationGroupNode(vis)

                    nodes.append(n)
                if len(nodes) > 0:
                    self.insertChildNodes(0, nodes)
                self.mPlotVisSettings = visSettings

    def findLayerIds(self):
        """
        Returns the layer ids of the spectral libraries used in the speclib widget's visualizations
        """
        layer_ids = []
        if slw := self.speclibWidget():
            for sl in slw.spectralLibraries():
                layer_ids.append(sl.id())
        return layer_ids

    def updateNodes(self, index, r1, r2):

        # PROFILES = dict()

        logger.info('update speclib nodes')
        slw = self.speclibWidget()
        if slw:
            for vis in slw.plotModel().visualizations():
                vis.isVisible()

        # settings = slw.plotModel().settingsMap()

        # if isinstance(self.mSpeclibWidget, SpectralLibraryWidget):
        #     sl: QgsVectorLayer = self.mSpeclibWidget.speclib()
        #     if is_spectral_library(sl):
        #         # count number of profiles
        #         n = 0
        #         for field in profile_field_list(sl):
        #             for f in sl.getFeatures(f'"{field.name()}" is not NULL'):
        #                 # show committed only?
        #                 # if f.id() >= 0:
        #                 n += 1
        #             PROFILES[field.name()] = n

        # if PROFILES != self.mPROFILES:
        #     self.profilesNode.removeAllChildren()
        #     new_nodes = []
        #     n_total = 0
        #     tt = [f'{len(PROFILES)} Spectral Profiles fields with:']
        #     for name, cnt in PROFILES.items():
        #         n_total += cnt
        #         node = LayerTreeNode(f'{name} {cnt}')
        #         node.setIcon(QIcon(r':/qps/ui/icons/profile.svg'))
        #         # node.setValue(cnt)
        #         tt.append(f'{name}: {cnt} profiles')
        #         new_nodes.append(node)
        #         self.profilesNode.addChildNode(node)
        #
        #     self.profilesNode.setTooltip('\n'.join(tt))
        #     self.profilesNode.setName(f'{n_total} Profiles')
        #     self.profilesNode.setValue(n_total)
        #
        #     self.mPROFILES = PROFILES


class MapDockTreeNode(DockTreeNode):
    """
    A TreeNode linked to a MapDock
    Acts like the QgsLayerTreeMapCanvasBridge
    """

    sigAddedLayers = pyqtSignal(list)
    sigRemovedLayers = pyqtSignal(list)

    def __init__(self, dock: MapDock):
        super(MapDockTreeNode, self).__init__(dock)

        # keep a reference on each map layer that is connected to a layer tree node
        self.mLayers: List[QgsMapLayer] = []
        self.mPreviousLayers: List[QgsMapLayer] = []

        self.setIcon(QIcon(':/enmapbox/gui/ui/icons/viewlist_mapdock.svg'))
        self.addedChildren.connect(self.onAddedChildren)
        self.removedChildren.connect(self.onRemovedChildren)
        self.dock: MapDock
        canvas: QgsMapCanvas = self.dock.mapCanvas()

        self.mTreeCanvasBridge = MapCanvasBridge(self, canvas)
        # self.mTreeCanvasBridge = QgsLayerTreeMapCanvasBridge(self, canvas)
        canvas.setCanvasBridge(self.mTreeCanvasBridge)
        self.sigAddedLayers.connect(dock.sigLayersAdded.emit)
        self.sigRemovedLayers.connect(dock.sigLayersRemoved.emit)

    def onAddedChildren(self, node, idxFrom, idxTo):
        layers: List[QgsMapLayer] = self.mLayers[:]
        self.updateCanvas()
        added = [lyr for lyr in self.mLayers if lyr not in layers]
        if len(added) > 0:
            self.sigAddedLayers.emit(added)
            pass

    def onRemovedChildren(self, node, idxFrom, idxTo):
        layers = self.mLayers[:]
        self.updateCanvas()
        removed = [lyr for lyr in layers if lyr not in self.mLayers]
        if len(removed) > 0:
            self.sigRemovedLayers[list].emit(removed)
            pass

    def mapCanvas(self) -> MapCanvas:
        """
        Returns the MapCanvas
        :return: MapCanvas
        """
        return self.dock.mapCanvas()

    def updateCanvas(self):
        """
        Calling routines should save a reference on layers in self.mLayers
        :return:
        """

        self.mLayers.clear()
        self.mLayers.extend([n.layer() for n in self.findLayers() if isinstance(n.layer(), QgsMapLayer)])

        # ensure that layers have a project
        unregistered = [lyr for lyr in self.mLayers if not isinstance(lyr.project(), QgsProject)]

        project = self.mapCanvas().project()

        if len(unregistered) > 0 and isinstance(project, QgsProject):
            project.addMapLayers(unregistered, False)

        self.mTreeCanvasBridge.setCanvasLayers()

    @staticmethod
    def visibleLayers(node) -> List[QgsMapLayer]:
        """
        Returns the QgsMapLayers from all sub-nodes the are set as 'visible'
        :param node:
        :return:
        """
        lyrs: List[QgsMapLayer] = []
        if isinstance(node, list):
            for child in node:
                lyrs.extend(MapDockTreeNode.visibleLayers(child))

        elif isinstance(node, QgsLayerTreeGroup):
            for child in node.children():
                lyrs.extend(MapDockTreeNode.visibleLayers(child))

        elif isinstance(node, QgsLayerTreeLayer):
            if node.isVisible() == Qt.CheckState.Checked:
                lyr = node.layer()
                if isinstance(lyr, QgsMapLayer):
                    lyrs.append(lyr)
                else:
                    pass
        else:
            raise NotImplementedError()

        return lyrs

    def removeLayerNodesByURI(self, uri: str):
        """
        Removes each layer node that relates to a source with the given uri
        :param uri:
        :type uri:
        :return:
        :rtype:
        """

        nodesToRemove = []
        for lyrNode in self.findLayers():
            lyr = lyrNode.layer()
            if isinstance(lyr, QgsMapLayer):
                uriLyr = lyrNode.layer().source()
                if uriLyr == uri:
                    nodesToRemove.append(lyrNode)

        for node in nodesToRemove:
            node.parent().takeChild(node)

    def addLayers(self, layers: List[QgsMapLayer]) -> List[QgsLayerTreeLayer]:

        nodes = [self.addLayer(lyr) for lyr in layers]
        return [n for n in nodes if n is not None]

    def insertLayer(self, idx, layerSource):
        """
        Inserts a new QgsMapLayer or SpatialDataSource on position idx by creating a new QgsMayTreeLayer node
        :param idx:
        :param layerSource:
        :return:
        """
        from enmapbox.gui.enmapboxgui import EnMAPBox

        mapLayers: List[QgsMapLayer] = []
        if isinstance(layerSource, QgsMapLayer):
            mapLayers.append(layerSource)
        else:
            pass
        emb = self.enmapBoxInstance()
        if isinstance(emb, EnMAPBox):
            emb.addSources(mapLayers)

        nodes = []
        for mapLayer in mapLayers:
            # QgsProject.instance().addMapLayer(mapLayer)
            nodes.append(QgsLayerTreeLayer(mapLayer))
            # self.layerNode.insertChildNode(idx, l)
        self.insertChildNodes(idx, nodes)


class DockManager(QObject):
    """
    Class to handle all DOCK related events
    """

    sigDockAdded = pyqtSignal(Dock)
    sigDockRemoved = pyqtSignal(Dock)
    sigDockWillBeRemoved = pyqtSignal(Dock)
    sigDockTitleChanged = pyqtSignal(Dock)

    def __init__(self, parent=None):
        super().__init__(parent=parent)
        self.mConnectedDockAreas = []
        self.mDocks: List[Dock] = list()
        self.mDataSourceManager: Optional[DataSourceManager] = None
        self.mMessageBar: QgsMessageBar = Optional[None]
        self.mProject: QgsProject = QgsProject.instance()
        from enmapbox.gui.enmapboxgui import EnMAPBox
        self.mEnMAPBoxInstance: Optional[EnMAPBox] = None

    def clear(self):
        """
        Removes all docks
        :return:
        """
        docks = self.docks()
        for dock in docks:
            self.removeDock(dock)

    def project(self) -> QgsProject:
        return self.mProject

    def setEnMAPBoxInstance(self, enmapBox):
        self.mEnMAPBoxInstance = enmapBox
        self.mEnMAPBoxInstance.project().layersWillBeRemoved.connect(self.onLayersWillBeRemoved)
        self.mProject = self.mEnMAPBoxInstance.project()
        for d in self.mDocks:
            d.setEnMAPBox(enmapBox)

    def enmapBoxInstance(self) -> Optional:
        return self.mEnMAPBoxInstance

    def setMessageBar(self, messageBar: QgsMessageBar):
        self.mMessageBar = messageBar

    def connectDataSourceManager(self, dataSourceManager: DataSourceManager):

        self.mDataSourceManager = dataSourceManager
        if self.mDataSourceManager.enmapBoxInstance():
            self.setEnMAPBoxInstance(self.mDataSourceManager.enmapBoxInstance())

    def dataSourceManager(self) -> DataSourceManager:
        return self.mDataSourceManager

    def mapDocks(self) -> List[MapDock]:
        return [d for d in self if isinstance(d, MapDock)]

    def spectraLibraryDocks(self) -> List[SpectralLibraryDock]:
        return [d for d in self if isinstance(d, SpectralLibraryDock)]

    def connectDockArea(self, dockArea: DockArea):

        if dockArea not in self.mConnectedDockAreas:
            dockArea.sigDragEnterEvent.connect(lambda event: self.onDockAreaDragDropEvent(dockArea, event))
            dockArea.sigDragMoveEvent.connect(lambda event: self.onDockAreaDragDropEvent(dockArea, event))
            dockArea.sigDragLeaveEvent.connect(lambda event: self.onDockAreaDragDropEvent(dockArea, event))
            dockArea.sigDropEvent.connect(lambda event: self.onDockAreaDragDropEvent(dockArea, event))
            self.mConnectedDockAreas.append(dockArea)

    def currentDockArea(self) -> Optional[DockArea]:
        """
        Returns the current dock area.
        """
        for dockArea in self.mConnectedDockAreas:
            if isinstance(dockArea, DockArea):
                return dockArea
        return None

    def onDockAreaDragDropEvent(self, dockArea: DockArea, event: QEvent):

        if isinstance(event, QDragEnterEvent):
            # check mime types we can handle
            mimeData: QMimeData = event.mimeData()

            if containsMapLayers(mimeData):
                event.setDropAction(Qt.DropAction.CopyAction)
                event.accept()
                return

        elif isinstance(event, QDragMoveEvent):
            event.accept()
            return
        elif isinstance(event, QDragLeaveEvent):
            event.accept()
            return

        elif isinstance(event, QDropEvent):
            mimeData: QMimeData = event.mimeData()

            # speclibs = extractSpectralLibraries(mimeData)
            # speclibUris = [s.source() for s in speclibs]

            layers = extractMapLayers(mimeData, project=self.project())
            rxSupportedFiles = re.compile(r'(xml|html|txt|csv|log|md|rst|qml)$')
            textfiles = []
            if len(layers) == 0:
                for url in mimeData.urls():
                    path = url.toLocalFile()
                    if os.path.isfile(path) and rxSupportedFiles.search(path):
                        textfiles.append(path)

            # register datasources

            # new_sources = self.mDataSourceManager.addDataSources(layers + textfiles)

            dropped_speclibs = []  # = [lyr for lyr in layers if is_spectral_library(lyr)]
            dropped_maplayers = []  # [lyr for lyr in layers if isinstance(lyr, QgsMapLayer) and lyr.isValid()]
            dropped_tables = []

            layers = [lyr for lyr in layers if isinstance(lyr, QgsMapLayer) and lyr.isValid()]
            self.project().addMapLayers(layers)
            for lyr in layers:
                if isinstance(lyr, QgsVectorLayer):
                    if is_spectral_library(lyr):
                        dropped_speclibs.append(lyr)
                    elif lyr.geometryType() in [Qgis.GeometryType.Unknown, Qgis.GeometryType.Null]:
                        dropped_tables.append(lyr)
                    else:
                        dropped_maplayers.append(lyr)
                else:
                    dropped_maplayers.append(lyr)

            if len(dropped_maplayers) > 0:
                NEW_DOCK = self.createDock(MapDock)
                if not isinstance(NEW_DOCK, MapDock):
                    raise ValueError('Unable to create MapDock')
                # layers = [s.asMapLayer() for s in dropped_maplayers]
                NEW_DOCK.addLayers(dropped_maplayers)

            if len(dropped_speclibs) > 0:
                # show 1st speclib
                NEW_DOCK = self.createDock(SpectralLibraryDock, speclib=dropped_speclibs[0])
                if not isinstance(NEW_DOCK, SpectralLibraryDock):
                    raise ValueError('Unable to create SpectralLibraryDock')

            if len(dropped_tables) > 0:
                for lyr in dropped_tables:
                    NEW_DOCK: AttributeTableDock = self.createDock(AttributeTableDock, layer=lyr)
                    if not isinstance(NEW_DOCK, AttributeTableDock):
                        raise ValueError('Unable to create AttributeTableDock')
            event.accept()

    def __len__(self):
        """
        Returns the number of Docks.
        :return: int
        """
        return len(self.mDocks)

    def __iter__(self):
        """
        Iterator over all Docks.
        """
        return iter(self.mDocks)

    def docks(self, dockType=None) -> List[Dock]:
        """
        Returns the managed docks.
        :param dockType: type of Dock to be returned. Default = None to return all Docks
        :return: [list-of-Docks controlled by this DockManager]
        """
        if isinstance(dockType, str):
            dockType = LUT_DOCKTYPES[dockType]
        if dockType is None:
            return self.mDocks[:]
        else:
            # handle wrapper types, e.g., when calling .dock(MapDock)
            return [d for d in self.mDocks if dockType.__name__ == d.__class__.__name__]

    def removeDock(self, dock):
        """
        Removes a Dock instances
        :param dock:
        :return:
        """
        if dock in self.mDocks:
            self.sigDockWillBeRemoved.emit(dock)
            self.mDocks.remove(dock)
            self.sigDockRemoved.emit(dock)
            if dock.container():
                dock.close()
            return True
        return False

    def createDock(self, dockType: Union[str, type, Any], *args,
                   cls=None,
                   position: str | None = None,
                   relativeTo=None,
                   **kwds) -> Dock:
        """
        Creates and returns a new Dock
        :param cls:
        :param dockType: str or Dock class, e.g. 'MAP' or MapDock
        :param args:
        :param kwds:
        :return:
        """

        if dockType not in LUT_DOCKTYPES.keys():
            raise ValueError(f'Unknown dockType "{dockType}"')

        if cls is None:
            cls = LUT_DOCKTYPES[dockType]  # use one of the hard-coded types

        # create the dock name
        existingDocks = self.docks(dockType)
        existingNames = [d.title() for d in existingDocks]
        n = len(existingDocks) + 1
        dockTypes = [MapDock, TextDock, MimeDataDock, WebViewDock, SpectralLibraryDock, AttributeTableDock]
        dockBaseNames = ['Map', 'Text', 'MimeData', 'HTML Viewer', 'Profiles', 'Attribute Table']
        baseName = 'Dock'
        if cls in dockTypes:
            baseName = dockBaseNames[dockTypes.index(cls)]
        name = kwds.get('name', None)
        if name is None:
            name = '{} #{}'.format(baseName, n)
            while name in existingNames:
                n += 1
                name = '{} #{}'.format(baseName, n)
            kwds['name'] = name

        dockArea = kwds.get('dockArea', self.currentDockArea())
        if not isinstance(dockArea, DockArea):
            raise ValueError('DockManager not connected to any DockArea yet. '
                             'Add DockAreas with connectDockArea(self, dockArea)')

        kwds['area'] = dockArea
        # kwds['parent'] = dockArea
        dock = None

        settings = EnMAPBoxSettings()
        # emb = self.enmapBoxInstance()
        if issubclass(cls, MapDock):  # allow subclasses
            dock = cls(*args, **kwds)

            if isinstance(self.mDataSourceManager, DataSourceManager):
                dock.sigLayersAdded.connect(self.mDataSourceManager.addDataSources)

            from enmapbox.gui.enmapboxgui import EnMAPBox
            if isinstance(self.mEnMAPBoxInstance, EnMAPBox):
                dock.sigRenderStateChanged.connect(self.mEnMAPBoxInstance.ui.mProgressBarRendering.toggleVisibility)
            dock.mapCanvas().setProject(self.project())
            dock.mapCanvas().enableMapTileRendering(True)
            dock.mapCanvas().setParallelRenderingEnabled(True)
            dock.mapCanvas().setPreviewJobsEnabled(True)
            dock.mapCanvas().setCachingEnabled(True)
            dock.mapCanvas().setMapUpdateInterval(250)

            c = settings.value(EnMAPBoxSettings.MAP_BACKGROUND)
            if isinstance(c, QColor):
                dock.mapCanvas().setCanvasColor(c)

        elif cls == TextDock:  # todo: allow subclasses for other dock types as well
            dock = TextDock(*args, **kwds)

        elif cls == MimeDataDock:
            dock = MimeDataDock(*args, **kwds)

        elif cls == WebViewDock:
            dock = WebViewDock(*args, **kwds)

        elif cls == SpectralLibraryDock:
            speclib = kwds.get('speclib', None)
            if isinstance(speclib, QgsVectorLayer):
                kwds['name'] = speclib.name()
            kwds['project'] = self.project()
            dock = SpectralLibraryDock(*args, **kwds)

            if isinstance(self.mMessageBar, QgsMessageBar):
                dock.mSpeclibWidget.setMainMessageBar(self.mMessageBar)

        elif cls == AttributeTableDock:
            dock = AttributeTableDock(*args, **kwds)
            layer = kwds.pop('layer', None)

            if isinstance(self.mMessageBar, QgsMessageBar):
                dock.setMessageBar(self.mMessageBar)

            if isinstance(layer, QgsVectorLayer):
                self.project().addMapLayer(layer)
                layer.willBeDeleted.connect(lambda *args, d=dock: self.removeDock(d))
                dock.setVectorLayer(layer)

        else:
            raise Exception('Unknown dock type: {}'.format(dockType))
        # dock.setParent(dockArea)
        dock.setEnMAPBox(self.enmapBoxInstance())
        if position is None:
            if isinstance(dock, SpectralLibraryDock):
                position = 'bottom'
            else:
                position = 'right'

        dockArea.addDock(dock, *args, position=position, relativeTo=relativeTo, **kwds)
        dock.setVisible(True)

        if dock not in self.mDocks:
            dock.sigClosed.connect(self.removeDock)
            self.mDocks.append(dock)
            self.sigDockAdded.emit(dock)

        return dock

    def onLayersWillBeRemoved(self, layer_ids: List[str]):

        to_remove = list()
        # for dock in self.spectraLibraryDocks():
        #     dock: SpectralLibraryDock
        #     if dock.speclib().id() in layer_ids:
        #         to_remove.append(dock)
        for dock in to_remove:
            self.removeDock(dock)


class DockManagerTreeModel(QgsLayerTreeModel):
    def __init__(self, dockManager: DockManager, parent=None):
        self.rootNode: LayerTreeNode = LayerTreeNode('<hidden root node>')

        super(DockManagerTreeModel, self).__init__(self.rootNode, parent)
        self.rootNode.setModel(self)

        self.columnNames = ['Property', 'Value']

        if isinstance(dockManager.project(), QgsProject):
            self.mProject = dockManager.project()
        else:
            self.mProject = QgsProject.instance()

        if True:
            """
             // display flags
              ShowLegend                 = 0x0001,  //!< Add legend nodes for layer nodes
              ShowRasterPreviewIcon      = 0x0002,  //!< Will use real preview of raster layer as icon (may be slow)
              ShowLegendAsTree           = 0x0004,  //!< For legends that support it, will show them in a tree instead
                                                         of a list (needs also ShowLegend). Added in 2.8
              DeferredLegendInvalidation = 0x0008,  //!< Defer legend model invalidation
              UseEmbeddedWidgets         = 0x0010,  //!< Layer nodes may optionally include extra embedded widgets
                                                         (if used in QgsLayerTreeView). Added in 2.16
              // behavioral flags
              AllowNodeReorder           = 0x1000,  //!< Allow reordering with drag'n'drop
              AllowNodeRename            = 0x2000,  //!< Allow renaming of groups and layers
              AllowNodeChangeVisibility  = 0x4000,  //!< Allow user to set node visibility with a check box
              AllowLegendChangeState     = 0x80
            """
            self.setFlag(QgsLayerTreeModel.Flag.ShowLegend, True)
            self.setFlag(QgsLayerTreeModel.Flag.ShowLegendAsTree, True)
            # self.setFlag(QgsLayerTreeModel.ShowRasterPreviewIcon, False)

            self.setFlag(QgsLayerTreeModel.Flag.DeferredLegendInvalidation, False)
            # self.setFlag(QgsLayerTreeModel.UseEmbeddedWidget, True)

            # behavioral
            self.setFlag(QgsLayerTreeModel.Flag.AllowNodeReorder, True)
            self.setFlag(QgsLayerTreeModel.Flag.AllowNodeRename, True)
            self.setFlag(QgsLayerTreeModel.Flag.AllowNodeChangeVisibility, True)
            self.setFlag(QgsLayerTreeModel.Flag.AllowLegendChangeState, True)
            # self.setFlag(QgsLayerTreeModel.ActionHierarchical, False)

            self.setAutoCollapseLegendNodes(10)

        self.mDockManager = dockManager

        for dock in dockManager:
            self.addDock(dock)

        self.mDockManager.sigDockAdded.connect(self.addDock)
        self.mDockManager.sigDockRemoved.connect(self.removeDock)

    def setProject(self, project: QgsProject):
        self.mProject = project

    def project(self) -> QgsProject:
        return self.mProject

    def findLayerTreeLayers(self, layer: Union[QgsMapLayer, str]) -> List[QgsLayerTreeLayer]:
        """
        Finds all QgsLayerTreeLayers related to a QgsMapLayer
        """
        if isinstance(layer, QgsMapLayer):
            lid = layer.id()
        elif isinstance(layer, str):
            lid = layer
        else:
            return []
        root: QgsLayerTree = self.rootGroup()
        results = [n for n in root.findLayers() if n.layerId() == lid]
        return results

    def findDockNode(
        self,
        object: Union[str, Dock, QgsMapCanvas, QgsRasterLayer, QgsVectorLayer, SpectralLibraryWidget]
    ) -> Optional[DockTreeNode]:
        """
        Returns a DockTreeNode that contains the given object
        :param object:
        :return:
        """
        if isinstance(object, Dock):
            for node in self.dockTreeNodes():
                if node.dock == object:
                    return node
        if isinstance(object, MapCanvas):
            return self.mapDockTreeNode(object)
        elif isinstance(object, SpectralLibraryWidget):
            for node in self.dockTreeNodes():
                if isinstance(node, SpeclibDockTreeNode) and node.speclibWidget() == object:
                    return node
        elif isinstance(object, QgsMapLayer):
            for node in self.dockTreeNodes():
                if isinstance(node, MapDockTreeNode) and node.findLayer(object):
                    return node
                elif isinstance(node, SpeclibDockTreeNode):
                    if object in node.speclibWidget().plotModel().sourceLayers():
                        return node

        else:
            node = self.rootNode.findGroup(str(object))
            if isinstance(node, DockTreeNode):
                return node
        return None

    def columnCount(self, index) -> int:
        # node = self.index2node(index)
        return 1
        #  if type(node) in [DockTreeNode, QgsLayerTreeGroup, QgsLayerTreeLayer]:
        #      return 1
        #  elif isinstance(node, LayerTreeNode):
        #      return 2
        #  else:
        #      return 1

    def supportedDragActions(self):
        """
        """
        return Qt.DropAction.CopyAction | Qt.DropAction.MoveAction

    def supportedDropActions(self) -> Qt.DropActions:
        """
        """
        return Qt.DropAction.CopyAction | Qt.DropAction.MoveAction

    def addDock(self, dock: Dock) -> Optional[DockTreeNode]:
        """
        Adds a Dock and returns the DockTreeNode
        :param dock:
        :return:
        """
        dockNode = createDockTreeNode(dock)
        if dockNode is None:
            return None
        dockNode.setEnMAPBoxInstance(self.mDockManager.enmapBoxInstance())

        if isinstance(dockNode, DockTreeNode):
            self.rootNode.addChildNode(dockNode)
            if self.rowCount() == 1:
                # fix for
                # https://bitbucket.org/hu-geomatics/enmap-box/issues/361/newly-created-mapview-is-not-checked-as
                QTimer.singleShot(500, self.update_docknode_visibility)
                pass
        return dockNode

    def update_docknode_visibility(self):

        QApplication.processEvents()

        if self.rowCount() > 0:
            idx0 = self.index(0, 0)
            idx1 = self.index(self.rowCount() - 1, 0)
            self.dataChanged.emit(idx0, idx1, [Qt.ItemDataRole.CheckStateRole])

    def canFetchMore(self, index) -> bool:
        node = self.index2node(index)
        if isinstance(node, LayerTreeNode):
            return len(node.children()) < node.fetchCount()
        return False

    def removeDock(self, dock):
        rootNode = self.rootNode
        to_remove = [n for n in rootNode.children() if isinstance(n, DockTreeNode) and n.dock == dock]
        keep_ref = [n.layer() for n in rootNode.findLayers()]
        self.removeNodes(to_remove)
        keep_ref.clear()

    def removeDataSources(self, dataSources: List[DataSource]):
        """
        Removes nodes that relate to a specific DataSource
        :param dataSource:
        :type dataSource:
        :return:
        :rtype:
        """
        if not isinstance(dataSources, list):
            dataSources = list(dataSources)

        docks_to_close = []
        for d in dataSources:
            if not isinstance(d, DataSource):
                raise ValueError(f'Expected DataSource: {d}')

            for node in self.rootNode.children():
                if isinstance(node, MapDockTreeNode):
                    # remove layers from map canvas
                    node.removeLayerNodesByURI(d.source())
                else:
                    # close docks linked to this source
                    if (
                        isinstance(node, AttributeTableDockTreeNode)
                        and isinstance(node.dock, AttributeTableDock)  # noqa
                        and isinstance(node.dock.vectorLayer(), QgsVectorLayer)  # noqa
                        and node.dock.vectorLayer().source() == d.source()  # noqa
                    ):
                        docks_to_close.append(node.dock)

                    elif isinstance(node, SpeclibDockTreeNode):
                        pass

        for dock in docks_to_close:
            self.mDockManager.removeDock(dock)

    def dockManager(self) -> DockManager:
        return self.mDockManager

    def dockTreeNodes(self) -> List[DockTreeNode]:
        return [n for n in self.rootNode.children() if isinstance(n, DockTreeNode)]

    def mapDockTreeNodes(self) -> List[MapDockTreeNode]:
        """
        Returns all MapDockTreeNodes
        :return: [list-of-MapDockTreeNodes]
        """
        return [n for n in self.dockTreeNodes() if isinstance(n, MapDockTreeNode)]

    def mapDockTreeNode(self, canvas: QgsMapCanvas) -> MapDockTreeNode:
        """
        Returns the MapDockTreeNode that is connected to `canvas`
        :param canvas: QgsMapCanvas
        :type canvas:
        :return: MapDockTreeNode
        :rtype:
        """
        for n in self.mapDockTreeNodes():
            if n.mapCanvas() == canvas:
                return n
        return None

    def mapCanvases(self) -> List[MapCanvas]:
        """
        Returns all MapCanvases
        :return: [list-of-MapCanvases]
        """
        return [n.mapCanvas() for n in self.mapDockTreeNodes() if isinstance(n.mapCanvas(), MapCanvas)]

    def mapLayerIds(self) -> List[str]:
        ids = []
        for node in self.mapDockTreeNodes():
            if isinstance(node, MapDockTreeNode):
                ids.extend(node.findLayerIds())
        return ids

    def mapLayers(self) -> List[QgsMapLayer]:
        """
        Returns all QgsMapLayer used in docks. e.g., layers in MapDocks, SpectralLibraryDocks. Includes
         invisible layers that and currently not added to a QgsMapCanvas
        :return: [list-of-QgsMapLayer]
        """
        layers = []
        for node in self.rootGroup().findLayers():
            lyr = node.layer()
            if isinstance(lyr, QgsMapLayer) and lyr not in layers:
                layers.append(lyr)

        for dockNode in self.rootGroup().children():
            if isinstance(dockNode, SpeclibDockTreeNode):
                for lyr in dockNode.sourceLayers():
                    if lyr not in layers:
                        layers.append(lyr)

        return layers

    def removeLayers(self, layerIds: List[str]):
        """Removes the node linked to map layers"""

        mapDockTreeNodes = [n for n in self.rootNode.children() if isinstance(n, MapDockTreeNode)]
        to_remove = []
        for mapDockTreeNode in mapDockTreeNodes:
            mapDockTreeNode: MapDockTreeNode
            for lid in layerIds:
                node = mapDockTreeNode.findLayer(lid)
                if isinstance(node, QgsLayerTreeLayer):
                    to_remove.append(node)
        self.removeNodes(to_remove)

    def removeNodes(self, nodes: List[QgsLayerTreeNode]):
        for n in nodes:
            if isinstance(n, QgsLayerTreeNode) and isinstance(n.parent(), QgsLayerTreeNode):
                if isinstance(n, SpeclibProfileVisualizationGroupNode):
                    vis = n.vis()
                    if isinstance(vis, ProfileVisualizationGroup):
                        slw = n.parent().speclibWidget()
                        slw.plotModel().removePropertyItemGroups([vis])

                n.parent().takeChild(n)
                n.setParent(None)

    def removeDockNode(self, node):
        self.removeNodes([node])
        # self.mDockManager.removeDock(node.dock)

    def flags(self, index):
        if not index.isValid():
            return Qt.ItemFlag.NoItemFlags
        node = self.index2node(index)
        if node is None:
            node = self.index2legendNode(index)
            if isinstance(node, QgsLayerTreeModelLegendNode):
                return self.legendNodeFlags(node)
                # return super(QgsLayerTreeModel,self).flags(index)
                # return Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsEditable
            else:
                return Qt.ItemFlag.NoItemFlags
        else:
            # print('node: {}  {}'.format(node, type(node)))
            dockNode = self.parentNodesFromIndices(index, nodeInstanceType=DockTreeNode)
            if len(dockNode) == 0:
                return Qt.ItemFlag.NoItemFlags
            elif len(dockNode) > 1:
                # print('DEBUG: Multiple docknodes selected')
                return Qt.ItemFlag.NoItemFlags
            else:
                dockNode = dockNode[0]

            column = index.column()
            isL1 = node.parent() == self.rootNode
            flags = Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable

            # normal tree nodes

            if isinstance(node, LayerTreeNode):
                if column == 0:

                    if isinstance(node, DockTreeNode):
                        flags = (
                            flags
                            | Qt.ItemFlag.ItemIsUserCheckable  # noqa: W503
                            | Qt.ItemFlag.ItemIsEditable  # noqa: W503
                            | Qt.ItemFlag.ItemIsDropEnabled  # noqa: W503
                        )

                        if isL1:
                            flags = flags | Qt.ItemFlag.ItemIsDropEnabled

                    if node.name() == 'Layers':
                        flags = flags | Qt.ItemFlag.ItemIsUserCheckable | Qt.ItemFlag.ItemIsEditable

                    if isinstance(node, CheckableLayerTreeNode):
                        flags = flags | Qt.ItemFlag.ItemIsUserCheckable
                    if isinstance(node, SpeclibProfileVisualizationGroupNode):
                        flags = flags | Qt.ItemFlag.ItemIsEditable
                if column == 1:
                    pass
                    # mapCanvas Layer Tree Nodes
            elif type(node) in [QgsLayerTreeLayer, QgsLayerTreeGroup]:
                if column == 0:
                    flags |= Qt.ItemFlag.ItemIsUserCheckable
                    flags |= Qt.ItemFlag.ItemIsEditable
                    flags |= Qt.ItemFlag.ItemIsDropEnabled
                    flags |= Qt.ItemFlag.ItemIsDragEnabled
            elif not isinstance(node, QgsLayerTree):
                pass
            else:
                pass

            if not isinstance(dockNode, MapDockTreeNode):
                flags = flags & ~Qt.ItemFlag.ItemIsDragEnabled
            return flags

    def headerData(self, section, orientation, role=None):
        if role == Qt.ItemDataRole.DisplayRole:
            return self.columnNames[section]
        return None

    def mimeTypes(self):
        # specifies the mime types handled by this model
        types = [MDF_ENMAPBOX_LAYERTREEMODELDATA,
                 MDF_QGIS_LAYERTREEMODELDATA,
                 MDF_TEXT_HTML,
                 MDF_TEXT_PLAIN,
                 MDF_URILIST]
        return types

    def canDropMimeData(self, data: QMimeData, action, row, column, parent):
        if 'application/x-vnd.qgis.qgis.uri' in data.formats():
            return True
        else:
            return super().canDropMimeData(data, action, row, column, parent)

    def dropMimeData(self, mimeData: QMimeData, action, row, column, parentIndex):

        if not parentIndex.isValid():
            return False

        # layerRegistry = None
        # if isinstance(EnMAPBox.instance(), EnMAPBox):
        #    layerRegistry = EnMAPBox.instance().mapLayerStore()

        # parentNode = self.index2node(parentIndex)
        # get parent DockNode
        dockNode = self.parentNodesFromIndices(parentIndex, nodeInstanceType=DockTreeNode)

        if len(dockNode) != 1:
            return False
        else:
            dockNode = dockNode[0]

        if isinstance(dockNode, MapDockTreeNode):

            parentLayerGroup = self.parentNodesFromIndices(parentIndex, nodeInstanceType=QgsLayerTreeGroup)
            if parentIndex.isValid() and row == -1:
                # if dropped onto group, insert at first position
                row = 0
            if not len(parentLayerGroup) == 1:
                raise ValueError('Expected exactly one parent layer group')

            parentLayerGroup = parentLayerGroup[0]

            ok = False
            qgisPid = None
            if 'application/qgis.application.pid' in mimeData.formats():
                qgisPid, ok = mimeData.data('application/qgis.application.pid').toInt()

                if ok and qgisPid != QCoreApplication.applicationPid():
                    raise NotImplementedError()
                else:
                    encodedLayerTreeData = mimeData.data('application/qgis.layertreemodeldata')

                    layerTreeDoc = QDomDocument()
                    if not layerTreeDoc.setContent(encodedLayerTreeData):
                        return False
                    rootLayerTreeElem = layerTreeDoc.documentElement()
                    if rootLayerTreeElem.tagName() != 'layer_tree_model_data':
                        return False
                    nodes = []
                    elem: QDomElement = rootLayerTreeElem.firstChildElement()
                    while not elem.isNull():
                        node = QgsLayerTreeNode.readXml(elem, self.project())
                        if isinstance(node, QgsLayerTreeNode):
                            nodes.append(node)
                        elem = elem.nextSiblingElement()

                    if len(nodes) == 0:
                        return False
                    parentLayerGroup.insertChildNodes(row, nodes)
                return True
            else:
                # try other approaches that extract the layer instances
                mapLayers = extractMapLayers(mimeData, project=self.project())
                if action == Qt.DropAction.CopyAction:
                    mapLayers = [lyr.clone() for lyr in mapLayers]

                i = row
                if len(mapLayers) > 0:
                    for lyr in mapLayers:
                        parentLayerGroup.insertLayer(i, lyr)
                        i += 1
                    return True

        elif isinstance(dockNode, TextDockTreeNode):
            pass

        return False

    def mimeData(self, indexes):
        indexes = sorted(indexes)

        if len(indexes) == 0:
            return None

        nodesFinal = self.indexes2nodes(indexes, True)

        mimeSuper = super(DockManagerTreeModel, self).mimeData(indexes)
        if True:
            return mimeSuper

        mimeData = QMimeData()
        doc = QDomDocument()
        rootElem = doc.createElement("dock_tree_model_data")
        context = QgsReadWriteContext()
        for node in nodesFinal:
            node.writeXml(rootElem, context)
        doc.appendChild(rootElem)
        mimeData.setData(MDF_ENMAPBOX_LAYERTREEMODELDATA, doc.toByteArray())

        if MDF_QGIS_LAYERTREEMODELDATA in mimeSuper.formats():
            mimeData.setData(MDF_ENMAPBOX_LAYERTREEMODELDATA, mimeSuper.data(MDF_QGIS_LAYERTREEMODELDATA))
            # mimeData.setData(MDF_LAYERTREEMODELDATA, mimeSuper.data(MDF_LAYERTREEMODELDATA))

        if QGIS_URILIST_MIMETYPE in mimeSuper.formats():
            mimeData.setData(QGIS_URILIST_MIMETYPE, mimeSuper.data(QGIS_URILIST_MIMETYPE))

        return mimeData

    def parentNodesFromIndices(self, indices, nodeInstanceType=DockTreeNode):
        """
        Returns all DockNodes contained or parent to the given indices
        :param indices:
        :return:
        """
        results = set()
        if type(indices) is QModelIndex:
            node = self.index2node(indices)
            while node is not None and not isinstance(node, nodeInstanceType):
                node = node.parent()
            if node is not None:
                results.add(node)
        else:
            for ind in indices:
                results.update(self.parentNodesFromIndices(ind, nodeInstanceType=nodeInstanceType))

        return list(results)

    def data(self, index, role):
        if not index.isValid():
            return None

        node = self.index2node(index)
        legendNode = self.index2legendNode(index)
        column = index.column()

        if isinstance(legendNode, QgsLayerTreeModelLegendNode):
            # print(('LEGEND', node, column, role))
            return super(DockManagerTreeModel, self).data(index, role)

        elif type(node) in [QgsLayerTreeLayer, QgsLayerTreeGroup, QgsLayerTree]:
            # print(('QGSNODE', node, column, role))
            if role == Qt.ItemDataRole.EditRole:
                pass

            if type(node) is QgsLayerTreeLayer and role == Qt.ItemDataRole.ToolTipRole:
                tt = super(DockManagerTreeModel, self).data(index, role)
                tt += f'<br>ID:<i>{node.layerId()}</i>'
                return tt

            if isinstance(node, QgsLayerTree) and column > 0:
                return None

            if column == 1:
                if role in [Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole]:
                    return node.name()

            return super(DockManagerTreeModel, self).data(index, role)
        elif isinstance(node, LayerTreeNode):

            if column == 0:

                if role in [Qt.ItemDataRole.DisplayRole, Qt.ItemDataRole.EditRole]:
                    return node.name()
                if role == Qt.ItemDataRole.DecorationRole:
                    return node.icon()
                if role == Qt.ItemDataRole.ToolTipRole:
                    return node.tooltip()
                if role == Qt.ItemDataRole.CheckStateRole:
                    if isinstance(node, DockTreeNode):
                        if isinstance(node.dock, Dock):
                            return Qt.CheckState.Checked if node.dock.isVisible() else Qt.CheckState.Unchecked
                    if isinstance(node, CheckableLayerTreeNode):
                        return node.checkState()
            elif column == 1:
                if role == Qt.ItemDataRole.DisplayRole:
                    # print(node.value())
                    return node.value()

                if role == Qt.ItemDataRole.EditRole:
                    return node.value()

            else:
                # if role == Qt.DisplayRole and isinstance(node, TreeNode):
                #    return node.value()
                return super(DockManagerTreeModel, self).data(index, role)

        return None

        # return super(DockManagerTreeModel, self).data(index, role)

    def setData(self, index, value, role=None):

        node = self.index2node(index)
        if node is None:
            node = self.index2legendNode(index)
            if isinstance(node, QgsLayerTreeModelLegendNode):
                # this does not work:
                # result = super(QgsLayerTreeModel,self).setData(index, value, role=role)
                if role == Qt.ItemDataRole.CheckStateRole and not self.testFlag(
                    QgsLayerTreeModel.Flag.AllowLegendChangeState
                ):
                    return False
                result = node.setData(value, role)
                if result:
                    self.dataChanged.emit(index, index)
                return result

        # parentNode = node.parent()

        result = False
        if isinstance(node, DockTreeNode) and isinstance(node.dock, Dock):
            if role == Qt.ItemDataRole.CheckStateRole:
                if value == Qt.CheckState.Unchecked:
                    node.dock.setVisible(False)
                else:
                    node.dock.setVisible(True)
                result = True
            if role == Qt.ItemDataRole.EditRole and len(value) > 0:
                node.dock.setTitle(value)
                result = True
        if isinstance(node, SpeclibProfileVisualizationGroupNode):
            if role == Qt.ItemDataRole.EditRole:
                vis: ProfileVisualizationGroup = node.vis()
                if isinstance(value, str) and len(value.strip()) > 0:
                    vis.mAutoName = False
                    vis.setText(value)
                else:
                    vis.mAutoName = True

        if isinstance(node, CheckableLayerTreeNode) and role == Qt.ItemDataRole.CheckStateRole:
            node.setCheckState(
                Qt.CheckState.Unchecked
                if value in [False, 0, Qt.CheckState.Unchecked] else Qt.CheckState.Checked
            )
            return True

        if type(node) in [QgsLayerTreeLayer, QgsLayerTreeGroup]:

            if role == Qt.ItemDataRole.CheckStateRole:
                node.setItemVisibilityChecked(value)
                mapDockNode = node.parent()
                while mapDockNode is not None and not isinstance(mapDockNode, MapDockTreeNode):
                    mapDockNode = mapDockNode.parent()

                if isinstance(mapDockNode, MapDockTreeNode):
                    mapDockNode.updateCanvas()
                    result = True
            if role == Qt.ItemDataRole.EditRole:
                if isinstance(node, QgsLayerTreeLayer):
                    node.setName(value)
                    result = True
                if isinstance(node, QgsLayerTreeGroup):
                    node.setName(value)
                    result = True

        if result:
            self.dataChanged.emit(index, index)
        return result


class DockManagerTreeProxyModel(QSortFilterProxyModel):

    def __init__(self, *args, **kwds):
        super().__init__(*args, **kwds)


class DockTreeView(QgsLayerTreeView):
    sigPopulateContextMenu = pyqtSignal(QMenu)

    def __init__(self, parent: QWidget = None):
        super(DockTreeView, self).__init__(parent)

        self.setHeaderHidden(False)
        self.header().setStretchLastSection(True)
        self.header().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        self.currentLayerChanged.connect(self.onCurrentLayerChanged)
        self.setEditTriggers(QAbstractItemView.EditTrigger.EditKeyPressed)

        self.mMenuProvider = DockManagerLayerTreeModelMenuProvider(self)
        self.setMenuProvider(self.mMenuProvider)

    def findParentMapDockTreeNode(self, node: QgsLayerTreeNode) -> MapDockTreeNode:
        while isinstance(node, QgsLayerTreeNode) and not isinstance(node, MapDockTreeNode):
            node = node.parent()
        if isinstance(node, MapDockTreeNode):
            return node
        else:
            return None

    def onCurrentLayerChanged(self, layer: QgsMapLayer):
        if not isinstance(layer, QgsMapLayer):
            return

        # find QgsLayerTreeNodes connects to this layer
        currentLayerNode = self.currentNode()
        if not (isinstance(currentLayerNode, QgsLayerTreeLayer) and currentLayerNode.layerId() == layer.id()):
            # find the QgsLayerTreeNode
            currentLayerNode = self.layerTreeModel().rootNode.findLayer(layer)

        map_node = self.findParentMapDockTreeNode(currentLayerNode)
        if isinstance(map_node, MapDockTreeNode):
            self.setCurrentMapCanvas(map_node.mapCanvas())

        for canvas in self.layerTreeModel().mapCanvases():
            if layer in canvas.layers():
                canvas.setCurrentLayer(layer)

        logger.info(f'current layer : {self.currentLayer()}\n'
                    f'current canvas: {self.currentMapCanvas()}')

    def selectedDockNodes(self) -> List[DockTreeNode]:

        nodes = []
        proxymodel = isinstance(self.model(), QSortFilterProxyModel)
        for idx in self.selectedIndexes():
            if proxymodel:
                node = self.layerTreeModel().index2node(self.model().mapToSource(idx))
            else:
                node = self.index2node(idx)

            if isinstance(node, DockTreeNode) and node not in nodes:
                nodes.append(node)
        return nodes

    def setCurrentMapCanvas(self, canvas: QgsMapCanvas):

        if canvas in self.mapCanvases():
            canvas.setProperty(KEY_LAST_CLICKED, time.time())
            return True
        else:
            return False

    def currentMapCanvas(self) -> Optional[MapCanvas]:
        """
        Returns the current MapCanvas, i.e. the MapCanvas that was clicked last
        :return:
        :rtype:
        """
        canvases = sorted(self.mapCanvases(), key=lambda c: c.property(KEY_LAST_CLICKED))
        if len(canvases) > 0:
            return canvases[-1]
        else:
            return None

    def mapCanvases(self) -> List[MapCanvas]:
        return self.layerTreeModel().mapCanvases()

    def setModel(self, model: DockManagerTreeModel):

        super(DockTreeView, self).setModel(model)
        model.rootNode.addedChildren.connect(self.onNodeAddedChildren)
        for c in model.rootNode.findChildren(LayerTreeNode):
            self.setColumnSpan(c)

    def enmapBoxInstance(self):
        m = self.model()
        if isinstance(m, QSortFilterProxyModel):
            m = m.sourceModel()
        if isinstance(m, DockManagerTreeModel):
            return m.mDockManager.enmapBoxInstance()
        return None

    def layerTreeModel(self) -> DockManagerTreeModel:
        return super().layerTreeModel()

    def onNodeAddedChildren(self, parent, iFrom, iTo):
        for i in range(iFrom, iTo + 1):
            node = parent.children()[i]
            if isinstance(node, LayerTreeNode):
                node.sigValueChanged.connect(self.setColumnSpan)

            self.setColumnSpan(node)

        n_added = iTo - iFrom + 1
        if isinstance(parent, DockTreeNode) and len(parent.children()) == n_added:
            parent.setExpanded(True)

        # select added layer
        if self.state() == QAbstractItemView.State.NoState:
            for child in reversed(parent.children()):
                if isinstance(child, QgsLayerTreeLayer):
                    idx = self.node2index(child)
                    self.setCurrentIndex(idx)
                    break

    def setColumnSpan(self, node):
        parent = node.parent()
        if parent is not None:
            model = self.layerTreeModel()
            idxNode = model.node2index(node)
            idxParent = model.node2index(parent)
            span = False
            if isinstance(node, LayerTreeNode):
                span = node.value() is None or '{}'.format(node.value()).strip() == ''
            elif type(node) in [QgsLayerTreeGroup, QgsLayerTreeLayer]:
                span = True

            m = self.model()
            # account for changes model() return between 3.16 and 3.18
            if isinstance(m, QSortFilterProxyModel):
                idxNode = m.mapFromSource(idxNode)
                idxParent = m.mapFromSource(idxParent)

            self.setFirstColumnSpanned(idxNode.row(), idxParent, span)
            # for child in node.children():
            #    self.setColumnSpan(child)


class DockManagerLayerTreeModelMenuProvider(QgsLayerTreeViewMenuProvider):
    # class Signals(QObject):
    #    sigPopulateContextMenu = pyqtSignal(QMenu)
    #
    #    def __init__(self, *args, **kwds):
    #        super().__init__(*args, **kwds)

    def __init__(self, treeView: DockTreeView):
        super(DockManagerLayerTreeModelMenuProvider, self).__init__()
        # QObject.__init__(self)
        self.mDockTreeView: DockTreeView = treeView
        # self.mSignals = DockManagerLayerTreeModelMenuProvider.Signals()

        self.mErrors: List[str] = list()

    def _report_exception(self, ex: Exception):
        msg = str(ex)
        if msg not in self.mErrors:
            print(msg, file=sys.stderr)
            self.mErrors.append(msg)

    def enmapboxInstance(self):
        return self.mDockTreeView.enmapBoxInstance()

    def createContextMenu(self) -> QMenu:

        view: DockTreeView = self.mDockTreeView
        node = view.currentNode()
        if node is None or node == self.mDockTreeView.layerTreeModel().rootGroup():
            return QMenu()

        menu = QMenu()
        menu.setToolTipsVisible(True)

        from enmapbox.gui.contextmenus import EnMAPBoxContextMenuRegistry
        EnMAPBoxContextMenuRegistry.instance().populateDataViewMenu(menu, view, node)

        # a last chance to add other menu actions
        # self.mSignals.sigPopulateContextMenu.emit(menu)
        view.sigPopulateContextMenu.emit(menu)

        return menu

    def addMapLayerMenuItems(self, node: QgsLayerTreeLayer, menu: QMenu, canvas: QgsMapCanvas, selectedLayerNodes):
        """
        Add menu actions that handle QgsMapLayers in general
        :param lyr:
        :param menu:
        :return:
        """
        lyr = node.layer()
        if isinstance(canvas, QgsMapCanvas):
            action = menu.addAction('Zoom to layer')
            action.setIcon(QIcon(':/images/themes/default/mActionZoomToLayer.svg'))
            action.triggered.connect(lambda *args, _lyr=lyr, c=canvas: self.onZoomToLayer(_lyr, c))

            action = menu.addAction('Set layer CRS to map canvas')
            action.triggered.connect(lambda: canvas.setDestinationCrs(lyr.crs()))

            def setLayerNameAsMapName(node, lyr):
                mapDock = node
                while not isinstance(mapDock, MapDockTreeNode):
                    mapDock = mapDock.parent()  # step up potential group nodes
                mapDock.setName(lyr.name())
                mapDock.dock.setTitle(lyr.name())

            action = menu.addAction('Set layer name as view name')
            action.triggered.connect(lambda: setLayerNameAsMapName(node, lyr))

            def onDuplicateLayer(n: QgsLayerTreeLayer):

                group = n.parent()
                if isinstance(group, QgsLayerTreeGroup):
                    lyrClone = n.layer().clone()
                    lyrClone.setName(f'{lyr.clone().name()} copy')
                    QgsLayerTreeUtils.insertLayerBelow(group, n.layer(), lyrClone)

            action = menu.addAction('Duplicate Layer')
            action.setIcon(QIcon(':/images/themes/default/mActionDuplicateLayer.svg'))
            action.triggered.connect(lambda *args, n=node: onDuplicateLayer(n))
            action.setEnabled(isinstance(lyr, QgsMapLayer))

            action = menu.addAction('Remove layer')
            action.setIcon(QIcon(':/images/themes/default/mActionRemoveLayer.svg'))
            action.setToolTip('Remove layer from map canvas')
            action.triggered.connect(
                lambda *arg, nodes=selectedLayerNodes: self.mDockTreeView.layerTreeModel().removeNodes(nodes))

        actionPasteStyle = menu.addAction('Paste Style')
        actionPasteStyle.triggered.connect(lambda *args, _lyr=lyr: pasteStyleFromClipboard(_lyr))
        cbmd: QMimeData = QApplication.clipboard().mimeData()
        actionPasteStyle.setEnabled(isinstance(cbmd, QMimeData) and MDF_QGIS_LAYER_STYLE in cbmd.formats())
        actionCopyStyle = menu.addAction('Copy Style')
        actionCopyStyle.triggered.connect(lambda *args, _lyr=lyr: pasteStyleToClipboard(_lyr))
        menu.addSeparator()

        action = menu.addAction('Copy layer path')
        action.triggered.connect(lambda: QApplication.clipboard().setText(lyr.source()))
        action = menu.addAction('Copy layer to QGIS')
        action.setIcon(QIcon(':/images/themes/default/mActionDuplicateLayer.svg'))
        action.setToolTip('Copy layer to QGIS')
        action.triggered.connect((lambda: self.onCopyLayerToQgisClicked(lyr)))

        action = menu.addAction('Save as...')
        action.setIcon(QIcon(':/images/themes/default/mActionFileSaveAs.svg'))
        action.triggered.connect(lambda *args, _lyr=lyr: self.onSaveAs(_lyr))

        if self.auxIsImpermanentLayer(lyr):
            action = menu.addAction('Make Permanent...')
            action.setIcon(QIcon(':/images/themes/default/mActionFileSave.svg'))
            action.triggered.connect((lambda *args, _lyr=lyr: self.onMakePermanent(_lyr)))

    def addVectorLayerMenuItems(self, node: QgsLayerTreeLayer, menu: QMenu):
        """
        Adds QgsVectorLayer specific menu items
        :param lyr:
        :param menu:
        :return:
        """
        lyr = node.layer()
        from enmapboxprocessing.algorithm.savelibraryasgeojsonalgorithm import SaveLibraryAsGeoJsonAlgorithm

        action = menu.addAction('Save as GeoJSON')
        action.alg = SaveLibraryAsGeoJsonAlgorithm()
        action.parameters = {action.alg.P_LIBRARY: lyr}
        action.triggered.connect(self.onRunProcessingAlgorithmClicked)
        menu.addSeparator()

    def addRasterLayerMenuItems(self, node: QgsLayerTreeLayer, menu: QMenu):
        """
        Adds QgsRasterLayer specific menu items
        :param lyr:
        :param menu:
        :return:
        """
        lyr = node.layer()
        from enmapboxprocessing.algorithm.inversetransformrasteralgorithm import InverseTransformRasterAlgorithm
        from enmapboxprocessing.algorithm.predictclassificationalgorithm import PredictClassificationAlgorithm
        from enmapboxprocessing.algorithm.predictclassprobabilityalgorithm import PredictClassPropabilityAlgorithm
        from enmapboxprocessing.algorithm.predictclusteringalgorithm import PredictClusteringAlgorithm
        from enmapboxprocessing.algorithm.predictregressionalgorithm import PredictRegressionAlgorithm
        from enmapboxprocessing.algorithm.transformrasteralgorithm import TransformRasterAlgorithm

        # add apply model shortcuts
        from enmapbox.gui.enmapboxgui import EnMAPBox
        enmapBox = self.enmapboxInstance()

        menu.addSeparator()

        submenu = menu.addMenu('Show spectral profile')

        if isinstance(enmapBox, EnMAPBox):

            def showInNewDock(_lyr):
                dock = enmapBox.createSpectralLibraryDock()
                enmapBox.showSpectralProfiles(_lyr, dock=dock)

            action = submenu.addAction('In new profile view')
            action.triggered.connect(lambda *args, _lyr=lyr: showInNewDock(_lyr))

            for dock in enmapBox.docks(SpectralLibraryDock):
                action = submenu.addAction(f'In view "{dock.title()}"')
                action.triggered.connect(
                    lambda *args, _dock=dock, _lyr=lyr: enmapBox.showSpectralProfiles(_lyr, dock=_dock))

        # add application shortcuts
        submenu = menu.addMenu(QIcon(':/images/themes/default/styleicons/color.svg'), 'Statistics and Visualization')

        from bandstatisticsapp import BandStatisticsApp
        action = submenu.addAction(BandStatisticsApp.title())
        action.setIcon(BandStatisticsApp.icon())
        action.triggered.connect(lambda: self.onBandStatisticsClicked(lyr))

        try:
            if lyr.bandCount() >= 2:
                from bivariatecolorrasterrendererapp import BivariateColorRasterRendererApp
                action: QAction = submenu.addAction(BivariateColorRasterRendererApp.title())
                action.setIcon(BivariateColorRasterRendererApp.icon())
                action.triggered.connect(lambda: self.onBivariateColorRasterRendererClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            from classfractionstatisticsapp import ClassFractionStatisticsApp
            action: QAction = submenu.addAction(ClassFractionStatisticsApp.title())
            action.setIcon(ClassFractionStatisticsApp.icon())
            action.triggered.connect(lambda: self.onClassFractionStatisticsClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if isinstance(lyr.renderer(), QgsPalettedRasterRenderer):
                from classificationstatisticsapp import ClassificationStatisticsApp
                action = submenu.addAction(ClassificationStatisticsApp.title())
                action.setIcon(ClassificationStatisticsApp.icon())
                action.triggered.connect(lambda: self.onClassificationStatisticsClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 3:
                from cmykcolorrasterrendererapp import CmykColorRasterRendererApp
                action = submenu.addAction(CmykColorRasterRendererApp.title())
                action.setIcon(CmykColorRasterRendererApp.icon())
                action.triggered.connect(lambda: self.onCmykColorRasterRendererClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 3:
                from colorspaceexplorerapp import ColorSpaceExplorerApp
                action = submenu.addAction(ColorSpaceExplorerApp.title())
                action.setIcon(ColorSpaceExplorerApp.icon())
                action.triggered.connect(lambda: self.onColorSpaceExplorerClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 3:
                from decorrelationstretchapp import DecorrelationStretchApp
                action: QAction = submenu.addAction(DecorrelationStretchApp.title())
                action.setIcon(DecorrelationStretchApp.icon())
                action.triggered.connect(lambda: self.onDecorrelationStretchClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 3:
                from hsvcolorrasterrendererapp import HsvColorRasterRendererApp
                action = submenu.addAction(HsvColorRasterRendererApp.title())
                action.setIcon(HsvColorRasterRendererApp.icon())
                action.triggered.connect(lambda: self.onHsvColorRasterRendererClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 1:
                from multisourcemultibandcolorrendererapp import MultiSourceMultiBandColorRendererApp
                action = submenu.addAction(MultiSourceMultiBandColorRendererApp.title())
                action.setIcon(MultiSourceMultiBandColorRendererApp.icon())
                action.triggered.connect(lambda: self.onMultiSourceMultiBandColorRendererClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        try:
            if lyr.bandCount() >= 2:
                from scatterplotapp import ScatterPlotApp
                action = submenu.addAction(ScatterPlotApp.title())
                action.setIcon(ScatterPlotApp.icon())
                action.triggered.connect(lambda: self.onScatterPlotClicked(lyr))
        except Exception as ex:
            self._report_exception(ex)

        # add processing algorithm shortcuts
        submenu = menu.addMenu(QIcon(':/images/themes/default/processingAlgorithm.svg'), 'Processing Algorithm')

        from enmapboxprocessing.algorithm.applymaskalgorithm import ApplyMaskAlgorithm
        alg = ApplyMaskAlgorithm()
        action = submenu.addAction(alg.displayName())
        action.alg = alg
        action.parameters = {
            alg.P_RASTER: lyr
        }
        action.triggered.connect(self.onRunProcessingAlgorithmClicked)

        classifiers = list()
        regressors = list()
        transformers = list()
        clusterers = list()

        if isinstance(enmapBox, EnMAPBox):
            for modelDataSource in enmapBox.dataSources('MODEL', False):
                modelDataSource: ModelDataSource

                if not (
                    isinstance(modelDataSource, ModelDataSource) and isinstance(modelDataSource.mSkopsObject, dict)
                ):
                    continue
                if modelDataSource.mSkopsObject.get('classifier') is not None:
                    classifiers.append(modelDataSource)
                if modelDataSource.mSkopsObject.get('regressor') is not None:
                    regressors.append(modelDataSource)
                if modelDataSource.mSkopsObject.get('transformer') is not None:
                    transformers.append(modelDataSource)
                if modelDataSource.mSkopsObject.get('clusterer') is not None:
                    clusterers.append(modelDataSource)

        if len(classifiers + regressors + transformers + clusterers) > 0:
            submenu = menu.addMenu(QIcon(':/images/themes/default/processingAlgorithm.svg'),
                                   'Apply model')
            for classifier in classifiers:
                submenu2 = submenu.addMenu(classifier.name())
                action: QAction = submenu2.addAction('Predict classification layer')
                action.alg = PredictClassificationAlgorithm()
                action.parameters = {
                    action.alg.P_CLASSIFIER: classifier.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)
                action: QAction = submenu2.addAction('Predict class probability layer')
                action.alg = PredictClassPropabilityAlgorithm()
                action.parameters = {
                    action.alg.P_CLASSIFIER: classifier.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)
            for regressor in regressors:
                submenu2 = submenu.addMenu(regressor.name())
                action: QAction = submenu2.addAction('Predict regression layer')
                action.alg = PredictRegressionAlgorithm()
                action.parameters = {
                    action.alg.P_REGRESSOR: regressor.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)
            for transformer in transformers:
                submenu2 = submenu.addMenu(transformer.name())
                action: QAction = submenu2.addAction('Transform raster layer')
                action.alg = TransformRasterAlgorithm()
                action.parameters = {
                    action.alg.P_TRANSFORMER: transformer.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)
                action: QAction = submenu2.addAction('Inverse transform raster layer')
                action.alg = InverseTransformRasterAlgorithm()
                action.parameters = {
                    action.alg.P_TRANSFORMER: transformer.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)
            for clusterer in clusterers:
                submenu2 = submenu.addMenu(clusterer.name())
                action: QAction = submenu2.addAction('Predict (unsupervised) classification layer')
                action.alg = PredictClusteringAlgorithm()
                action.parameters = {
                    action.alg.P_CLUSTERER: clusterer.source(),
                    action.alg.P_RASTER: lyr
                }
                action.triggered.connect(self.onRunProcessingAlgorithmClicked)

            action = menu.addAction('Raster Layer Styling')
            action.setToolTip('Open layer in Raster Layer Styling panel')
            action.setIcon(QIcon(':/images/themes/default/propertyicons/symbology.svg'))
            action.triggered.connect(lambda *args, _lyr=lyr: self.onRasterLayerStylingClicked(_lyr))

    def onSaveAs(self, layer: QgsMapLayer):
        """
        Saves vector / raster layers
        """
        emb = self.enmapboxInstance()
        if emb is None:
            return

        if isinstance(layer, QgsRasterLayer):
            from enmapboxprocessing.algorithm.saverasterlayerasalgorithm import SaveRasterAsAlgorithm
            parameters = {SaveRasterAsAlgorithm.P_RASTER: layer}
            emb.showProcessingAlgorithmDialog(SaveRasterAsAlgorithm().fullId(), parameters, parent=None)

        elif isinstance(layer, QgsVectorLayer):
            parameters = dict(INPUT=layer)
            emb.showProcessingAlgorithmDialog('native:savefeatures', parameters, parent=None)

    def auxIsImpermanentLayer(self, layer: QgsMapLayer):

        if layer.source().startswith('/vsimem/'):  # GDAL VSIMEM
            return True
        if layer.providerType() == 'memory':  # QGIS temporary scratch layer
            return True
        if basename(dirname(dirname(layer.source()))).startswith('processing_'):  # QGIS Processing temp output
            return True
        return False

    def onMakePermanent(self, layer: QgsMapLayer):
        """
        Saves vector / raster layers
        """
        from enmapbox.gui.enmapboxgui import EnMAPBox
        enmapBox: EnMAPBox = self.enmapboxInstance()
        if enmapBox is None:
            return

        if isinstance(layer, QgsRasterLayer):
            # We better use the EnMAP-Box algo, which will take care of metadata, instead of the QGIS dialog/algo.
            from enmapboxprocessing.algorithm.saverasterlayerasalgorithm import SaveRasterAsAlgorithm
            parameters = {SaveRasterAsAlgorithm.P_RASTER: layer}
            dlg = enmapBox.showProcessingAlgorithmDialog(
                SaveRasterAsAlgorithm().fullId(), parameters, modal=True
            )
        elif isinstance(layer, QgsVectorLayer):
            parameters = {'INPUT': layer}
            dlg = enmapBox.showProcessingAlgorithmDialog('native:savefeatures', parameters, modal=True)
        else:
            raise ValueError()

        if len(list(dlg.results().values())) != 0:
            filename = list(dlg.results().values())[0]
            if isinstance(layer, QgsRasterLayer):
                newLayer = QgsRasterLayer(filename)
            elif isinstance(layer, QgsVectorLayer):
                newLayer = QgsVectorLayer(filename)
            else:
                raise ValueError()
            Utils().setLayerDataSource(layer, newLayer.dataProvider().name(), filename)

    def onZoomToLayer(self, lyr: QgsMapLayer, canvas: QgsMapCanvas):
        """
        Zooms a QgsMapCanvas to the extent of a QgsMapLayer
        :param lyr:
        :type lyr:
        :param canvas:
        :type canvas:
        :return:
        :rtype:
        """
        ext = SpatialExtent.fromLayer(lyr).toCrs(canvas.mapSettings().destinationCrs())
        if isinstance(ext, SpatialExtent):
            canvas.setExtent(ext)
        else:
            pass

    def openAttributeTable(self, layer: QgsVectorLayer):
        from enmapbox.gui.enmapboxgui import EnMAPBox
        emb = EnMAPBox.instance()
        if isinstance(emb, EnMAPBox) and isinstance(layer, QgsVectorLayer):
            from enmapbox.gui.dataviews.attributetabledock import AttributeTableDock
            emb.createDock(AttributeTableDock, layer=layer)

    def openSpectralLibraryView(self, layer: QgsVectorLayer):
        from enmapbox.gui.enmapboxgui import EnMAPBox
        emb = EnMAPBox.instance()
        if isinstance(emb, EnMAPBox) and isinstance(layer, QgsVectorLayer):
            from enmapbox.gui.dataviews.spectrallibrarydock import SpectralLibraryDock
            emb.createDock(SpectralLibraryDock, speclib=layer)

    def onAddGroup(self):
        """
        Create a new layer group
        """
        node = self.mDockTreeView.currentNode()

        newNode = QgsLayerTreeGroup(name='Group')
        if isinstance(node, QgsLayerTree):
            node.insertChildNode(0, newNode)
        elif isinstance(node, (QgsLayerTreeGroup, QgsLayerTreeLayer)):
            parent = node.parent()
            if isinstance(parent, QgsLayerTreeGroup):
                index = parent.children().index(node) + 1
                parent.insertChildNode(index, newNode)

    def onBandStatisticsClicked(self, layer: QgsRasterLayer):
        from bandstatisticsapp import BandStatisticsDialog
        self.bandStatisticsDialog = BandStatisticsDialog(parent=self.mDockTreeView)
        self.bandStatisticsDialog.show()
        self.bandStatisticsDialog.mLayer.setLayer(layer)
        self.bandStatisticsDialog.mAddRendererBands.click()

    def onScatterPlotClicked(self, layer: QgsRasterLayer):
        from scatterplotapp import ScatterPlotDialog
        self.scatterPlotDialog = ScatterPlotDialog(parent=self.mDockTreeView)
        self.scatterPlotDialog.show()
        self.scatterPlotDialog.mLayerX.setLayer(layer)
        self.scatterPlotDialog.mLayerY.setLayer(layer)
        self.scatterPlotDialog.mBandX.setBand(1)
        self.scatterPlotDialog.mBandY.setBand(2)

    def onClassificationStatisticsClicked(self, layer: QgsRasterLayer):
        from classificationstatisticsapp import ClassificationStatisticsDialog
        self.classificationStatisticsDialog = ClassificationStatisticsDialog(parent=self.mDockTreeView)
        self.classificationStatisticsDialog.show()
        self.classificationStatisticsDialog.mLayer.setLayer(layer)

    def onClassFractionStatisticsClicked(self, layer: QgsRasterLayer):
        from classfractionstatisticsapp import ClassFractionStatisticsDialog
        self.classFractionStatisticsDialog = ClassFractionStatisticsDialog(parent=self.mDockTreeView)
        self.classFractionStatisticsDialog.show()
        self.classFractionStatisticsDialog.mLayer.setLayer(layer)

    def onColorSpaceExplorerClicked(self, layer: QgsRasterLayer):
        from colorspaceexplorerapp import ColorSpaceExplorerDialog
        self.colorSpaceExplorerDialog = ColorSpaceExplorerDialog(parent=self.mDockTreeView)
        self.colorSpaceExplorerDialog.show()
        self.colorSpaceExplorerDialog.mLayer.setLayer(layer)

    def onDecorrelationStretchClicked(self, layer: QgsRasterLayer):
        from decorrelationstretchapp import DecorrelationStretchDialog
        self.decorrelationStretchDialog = DecorrelationStretchDialog(parent=self.mDockTreeView)
        self.decorrelationStretchDialog.show()
        self.decorrelationStretchDialog.mLayer.setLayer(layer)

    def onBivariateColorRasterRendererClicked(self, layer: QgsRasterLayer):
        from bivariatecolorrasterrendererapp import BivariateColorRasterRendererDialog
        self.bivariateColorRasterRendererDialog = BivariateColorRasterRendererDialog(parent=self.mDockTreeView)
        self.bivariateColorRasterRendererDialog.show()
        self.bivariateColorRasterRendererDialog.mLayer.setLayer(layer)

    def onCmykColorRasterRendererClicked(self, layer: QgsRasterLayer):
        from cmykcolorrasterrendererapp import CmykColorRasterRendererDialog
        self.cmykColorRasterRendererDialog = CmykColorRasterRendererDialog(parent=self.mDockTreeView)
        self.cmykColorRasterRendererDialog.show()
        self.cmykColorRasterRendererDialog.mLayer.setLayer(layer)

    def onHsvColorRasterRendererClicked(self, layer: QgsRasterLayer):
        from hsvcolorrasterrendererapp import HsvColorRasterRendererDialog
        self.hsvColorRasterRendererDialog = HsvColorRasterRendererDialog(parent=self.mDockTreeView)
        self.hsvColorRasterRendererDialog.show()
        self.hsvColorRasterRendererDialog.mLayer.setLayer(layer)

    def onMultiSourceMultiBandColorRendererClicked(self, layer: QgsRasterLayer):
        from multisourcemultibandcolorrendererapp import MultiSourceMultiBandColorRendererDialog
        self.multiSourceMultiBandColorRendererDialog = MultiSourceMultiBandColorRendererDialog(
            parent=self.mDockTreeView)
        self.multiSourceMultiBandColorRendererDialog.show()
        self.multiSourceMultiBandColorRendererDialog.mLayer1.setLayer(layer)
        self.multiSourceMultiBandColorRendererDialog.mLayer2.setLayer(layer)
        self.multiSourceMultiBandColorRendererDialog.mLayer3.setLayer(layer)
        self.multiSourceMultiBandColorRendererDialog.onApplyClicked()

    def onCopyLayerToQgisClicked(self, layer: QgsMapLayer):
        layer2 = layer.clone()
        QgsProject.instance().addMapLayer(layer2, True)

    def onRunProcessingAlgorithmClicked(self):
        from enmapboxprocessing.enmapalgorithm import EnMAPProcessingAlgorithm
        from enmapbox.gui.enmapboxgui import EnMAPBox
        enmapBox = EnMAPBox.instance()

        action = self.mDockTreeView.sender()
        alg: EnMAPProcessingAlgorithm = action.alg
        parameters: Dict = action.parameters
        enmapBox.showProcessingAlgorithmDialog(alg.fullId(), parameters, True, True)

    def onRasterLayerStylingClicked(self, layer: QgsRasterLayer):
        from rasterlayerstylingapp import RasterLayerStylingApp
        dockPanel: DockPanelUI = self.enmapboxInstance().ui.dockPanel
        dockPanel.mRasterLayerStyling.setChecked(True)
        RasterLayerStylingApp.panel().mLayer.setLayer(layer)


class DockPanelUI(QgsDockWidget):
    mRasterLayerStyling: QToolButton

    def __init__(self, parent=None):
        super(DockPanelUI, self).__init__(parent)
        loadUi(enmapboxUiPath('dockpanel.ui'), self)
        self.mDockManager: DockManager = None
        self.mDockManagerTreeModel: DockManagerTreeModel = None
        self.mMenuProvider: DockManagerLayerTreeModelMenuProvider = None

        self.dockTreeView: DockTreeView
        self.actionRemoveSelected: QAction
        self.btnRemoveSource: QToolButton

        self.btnRemoveSource.setDefaultAction(self.actionRemoveSelected)
        self.actionRemoveSelected.triggered.connect(self.onRemoveSelected)

        self.mRasterLayerStyling.toggled.connect(self.onRasterLayerStylingToggled)
        self.mRasterLayerStyling.setToolTip('Open the Raster Layer Styling panel')

        # self.dockTreeView.currentLayerChanged.connect(self.onSelectionChanged)
        self.tbFilterText.textChanged.connect(self.setFilter)
        # self.tbFilterText.hide()  # see #167
        self.initActions()

    def setFilter(self, pattern: str):
        if Qgis.QGIS_VERSION < '3.18':
            return
        proxyModel = self.dockTreeView.proxyModel()
        if isinstance(proxyModel, QgsLayerTreeProxyModel):
            proxyModel.setFilterText(pattern)

    def onRasterLayerStylingToggled(self):
        from rasterlayerstylingapp import RasterLayerStylingApp
        panel = RasterLayerStylingApp.panel()
        if panel is None:
            return

        panel.setVisible(self.mRasterLayerStyling.isChecked())
        if panel.isVisible():
            from enmapbox.gui.enmapboxgui import EnMAPBox
            enmapBox = EnMAPBox.instance()
            panel.mLayer.setLayer(enmapBox.currentLayer())

    def onRemoveSelected(self):
        tv: DockTreeView = self.dockTreeView
        model = self.dockManagerTreeModel()
        if isinstance(model, DockManagerTreeModel):
            nodes = tv.selectedNodes()
            dockNodes = [n for n in nodes if isinstance(n, DockTreeNode)]
            layerOrGroup = [
                n for n in nodes
                if isinstance(n, (QgsLayerTreeLayer, QgsLayerTreeGroup)) and not isinstance(n, DockTreeNode)
            ]

            self.mDockManagerTreeModel.removeNodes(layerOrGroup)

            for n in dockNodes:
                self.mDockManager.removeDock(n.dock)
            # docks = [n.dock for n in self.dockTreeView.selectedNodes() if isinstance(n, DockTreeNode)]
            # for dock in docks:
            #    self.mDockManagerTreeModel.removeDock(dock)

    def initActions(self):
        self.btnCollapse.setDefaultAction(self.actionCollapseTreeNodes)
        self.btnExpand.setDefaultAction(self.actionExpandTreeNodes)

        self.actionCollapseTreeNodes.triggered.connect(self.dockTreeView.collapseAllNodes)
        self.actionExpandTreeNodes.triggered.connect(self.dockTreeView.expandAllNodes)

    def connectDockManager(self, dockManager: DockManager):
        """
        Connects the DockPanelUI with a DockManager
        :param dockManager:
        :return:
        """

        self.mDockManager: DockManager = dockManager
        self.mDockManagerTreeModel = DockManagerTreeModel(self.mDockManager)
        # self.mDockManagerProxyModel.setSourceModel(self.mDockManagerTreeModel)
        self.dockTreeView: DockTreeView
        self.dockTreeView.setModel(self.mDockManagerTreeModel)

        m = self.dockTreeView.layerTreeModel()
        if not self.mDockManagerTreeModel == m:
            raise ValueError('mDockManagerTreeModel != dockTreeView.layerTreeModel()')
        if not isinstance(m, QgsLayerTreeModel):
            raise ValueError('m is not a QgsLayerTreeModel')

        # self.mMenuProvider = self.dockTreeView.menuProvider()
        # self.dockTreeView.setMenuProvider(self.mMenuProvider)

    def dockManagerTreeModel(self) -> DockManagerTreeModel:
        return self.dockTreeView.layerTreeModel()


class MapCanvasBridge(QgsLayerTreeMapCanvasBridge):

    def __init__(self, root: MapDockTreeNode, canvas: QgsMapCanvas, parent=None):
        super(MapCanvasBridge, self).__init__(root, canvas)
        self.setAutoSetupOnFirstLayer(True)
        self.mFirstCRS: Optional[QgsCoordinateReferenceSystem] = None

    def setCanvasLayers(self) -> None:
        canvas: MapCanvas = self.mapCanvas()
        super().setCanvasLayers()

        if not isinstance(self.mFirstCRS, QgsCoordinateReferenceSystem):

            for node in self.rootGroup().findLayers():
                if node.isVisible() and isinstance(node.layer(), QgsMapLayer) and node.layer().crs().isValid():
                    self.mFirstCRS = node.layer().crs()
                    canvas.setDestinationCrs(self.mFirstCRS)
                    canvas.zoomToFullExtent()
                    break


def createDockTreeNode(dock: Dock) -> Optional[DockTreeNode]:
    """
    Returns a DockTreeNode corresponding to a Dock
    :param dock:
    :param parent:
    :return:
    """
    if isinstance(dock, MapDock):
        return MapDockTreeNode(dock)
    elif isinstance(dock, TextDock):
        return TextDockTreeNode(dock)
    elif isinstance(dock, SpectralLibraryDock):
        return SpeclibDockTreeNode(dock)
    elif isinstance(dock, AttributeTableDock):
        return AttributeTableDockTreeNode(dock)
    elif isinstance(dock, Dock):
        return DockTreeNode(dock)
    return None


class CheckableLayerTreeNode(LayerTreeNode):
    sigCheckStateChanged = pyqtSignal(Qt.CheckState)

    def __init__(self, *args, **kwds):
        super(CheckableLayerTreeNode, self).__init__(*args, **kwds)
        self.mCheckState = Qt.CheckState.Unchecked

    def setCheckState(self, checkState):
        if isinstance(checkState, bool):
            checkState = Qt.CheckState.Checked if checkState else Qt.CheckState.Unchecked
        old = self.mCheckState
        self.mCheckState = checkState
        if old != self.mCheckState:
            self.setItemVisibilityChecked(checkState == Qt.CheckState.Checked)
            # self.sigCheckStateChanged.emit(self.mCheckState)

    def checkState(self):
        return self.mCheckState


class ActionTreeNode(CheckableLayerTreeNode):

    def __init__(self, *args, name=None, action: QAction = None, **kwds):
        if not isinstance(name, str):
            name = action.text() if isinstance(action, QAction) else '<dummy>'
        super().__init__(*args, name=name, **kwds)

        self.mAction = None
        if isinstance(action, QAction):
            self.connectAction(action)

    def icon(self):
        if isinstance(self.mAction, QAction):
            return self.mAction.icon()
        return None

    def connectAction(self, action: QAction):

        self.mAction = action
        # self.setCheckState(action.isChecked())
        action.toggled.connect(self.onActionToggled)
        action.changed.connect(self.onActionChanged)

    def onActionToggled(self, checked: bool):
        state = Qt.CheckState.Checked if checked else Qt.CheckState.Unchecked
        super().setCheckState(state)
        self.sigCheckStateChanged.emit(state)

    def onActionChanged(self):
        if isinstance(self.mAction, QAction):
            # todo: how to activate/disable a QgsLayerTreeNode
            # state = 'enabled' if self.mAction.isEnabled() else 'disabled'
            pass

        # self.setCustomProperty('tree-state', state)

    def checkState(self):
        a: QAction = self.mAction
        if isinstance(a, QAction) and a.isCheckable() and a.isChecked():
            return Qt.CheckState.Checked
        return Qt.CheckState.Unchecked

    def setCheckState(self, checkState):

        state: bool = True if checkState == Qt.CheckState.Checked else False
        if isinstance(self.mAction, QAction):
            self.mAction.setChecked(state)
            self.mAction.toggled.emit(state)


class LayerTreeViewMenuProvider(QgsLayerTreeViewMenuProvider):

    def __init__(self, treeView: DockTreeView):
        super(LayerTreeViewMenuProvider, self).__init__()
        self.treeView = treeView
        self.model: DockManagerTreeModel = treeView.layerTreeModel()

    def currentNode(self):
        return self.treeView.currentNode()

    def currentIndex(self):
        return self.treeView.currentIndex()

    def currentColumnName(self):
        return self.model.columnNames[self.currentIndex().column()]

    def createContextMenu(self):
        """
        Returns the current nodes contextMenu.
        Overwrite to add TreeViewModel specific logic.
        :return:
        """
        node = self.currentNode()
        if isinstance(node, LayerTreeNode):
            return self.currentNode().populateContextMenu()
        else:
            return QMenu()


class SpeclibProfileVisualizationGroupNode(CheckableLayerTreeNode):

    def __init__(self, vis: ProfileVisualizationGroup, **kwds):
        super().__init__(name=vis.text(), **kwds)
        self.mVis = vis

    def vis(self) -> ProfileVisualizationGroup:
        return self.mVis

    def name(self):
        return self.mVis.text()

    def tooltip(self):
        return self.mVis.data(Qt.ItemDataRole.ToolTipRole)

    def icon(self):
        ps = self.vis().plotStyle()
        return QIcon(ps.createPixmap(QSize(16, 16), hline=True))

    def setCheckState(self, checkState):
        self.vis().setCheckState(checkState)

    def checkState(self):
        return Qt.CheckState.Checked if self.vis().isVisible() else Qt.CheckState.Unchecked


class DockTypes(object):
    """
    Enumeration that defines the standard dock types.
    """
    MapDock = 'MAP'
    TextDock = 'TEXT'
    MimeDataDock = 'MIME'
    WebViewDock = 'WEBVIEW'
    SpectralLibraryDock = 'SPECLIB'
    AttributeTableDock = 'ATTRIBUTES'


LUT_DOCKTYPES = {DockTypes.MapDock: MapDock,
                 DockTypes.TextDock: TextDock,
                 DockTypes.MimeDataDock: MimeDataDock,
                 DockTypes.WebViewDock: WebViewDock,
                 DockTypes.SpectralLibraryDock: SpectralLibraryDock,
                 DockTypes.AttributeTableDock: AttributeTableDock
                 }

for cls in set(LUT_DOCKTYPES.values()):
    LUT_DOCKTYPES[cls] = cls
