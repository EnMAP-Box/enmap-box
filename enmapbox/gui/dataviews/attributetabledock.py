from typing import Optional

from qgis.core import QgsVectorLayer
from qgis.gui import QgsMessageBar

from enmapbox.gui.dataviews.docks import Dock
from enmapbox.qgispluginsupport.qps.vectorlayertools import VectorLayerTools


class AttributeTableDock(Dock):
    """
    A dock to show a VectorLayer attribute table
    """

    def __init__(self,
                 layer: Optional[QgsVectorLayer] = None,
                 *args,
                 message_bar: Optional[QgsMessageBar] = None,
                 vector_layer_tools: Optional[VectorLayerTools] = None,
                 **kwds):
        super(AttributeTableDock, self).__init__(*args, **kwds)
        self.attributeTableWidget = None
        self.messageBar = message_bar
        self.vectorLayerTools = vector_layer_tools
        if layer is not None:
            self.setVectorLayer(layer)

    def setMessageBar(self, message_bar: QgsMessageBar):
        self.messageBar = message_bar
        if self.attributeTableWidget is not None:
            self.attributeTableWidget.setMainMessageBar(self.messageBar)

    def setVectorLayerTools(self, vectorLayerTools: VectorLayerTools):
        if self.attributeTableWidget is not None:
            self.attributeTableWidget.setVectorLayerTools(vectorLayerTools)

    def setVectorLayer(self, layer: QgsVectorLayer):
        """
        Sets or replaces the vector layer displayed in this dock.
        The old attributeTableWidget is removed (if present) and a new one is created.

        :param layer: QgsVectorLayer The new vector layer to display
        """
        from enmapbox.qgispluginsupport.qps.layerproperties import AttributeTableWidget

        # Remove the old widget from the layout if it exists
        if self.attributeTableWidget is not None:
            w = self.attributeTableWidget
            self.layout.removeWidget(self.attributeTableWidget)
            w.setParent(None)

        # Create a new AttributeTableWidget for the new layer
        self.attributeTableWidget = AttributeTableWidget(layer)
        if self.messageBar is not None:
            self.attributeTableWidget.setMainMessageBar(self.messageBar)

        if self.vectorLayerTools:
            self.attributeTableWidget.setVectorLayerTools(self.vectorLayerTools)

        # Add the new widget to the layout
        self.addWidget(self.attributeTableWidget, 0, 0)

        # Update the dock title
        self.updateTitle(self.attributeTableWidget.windowTitle())

        # Connect the new widget's title changes
        self.attributeTableWidget.windowTitleChanged.connect(self.updateTitle)

    def updateTitle(self, title: str):
        # we need to get a short name, not the entire title
        self.setTitle(title.split('::')[0].strip())

    def vectorLayer(self) -> Optional[QgsVectorLayer]:
        """Returns the currently displayed vector layer, or None if no layer is set."""
        if self.attributeTableWidget is not None:
            return self.attributeTableWidget.mLayer
        return None
