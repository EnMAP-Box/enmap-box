"""
Unit tests for the AttributeTableDock class
"""
import unittest

from qgis.PyQt.QtWidgets import QMainWindow
from qgis.core import QgsVectorLayer

from enmapbox import initAll
from enmapbox.exampledata import landcover_polygon
from enmapbox.gui.dataviews.attributetabledock import AttributeTableDock
from enmapbox.gui.dataviews.dockarea import DockArea
from enmapbox.testing import TestCase, start_app

app = start_app()
initAll()


class AttributeTableDockTestCase(TestCase):

    def test_attributetabledock_init(self):
        """Test that AttributeTableDock initializes correctly with a vector layer"""
        # Create a vector layer
        vectorLayer = QgsVectorLayer(landcover_polygon, 'landcover', 'ogr')
        self.assertTrue(vectorLayer.isValid())

        # Create the dock
        dock = AttributeTableDock()

        self.assertIsInstance(dock, AttributeTableDock)
        self.assertIsNone(dock.attributeTableWidget)
        dock.setVectorLayer(vectorLayer)
        self.assertIsNotNone(dock.attributeTableWidget)
        self.assertEqual(dock.vectorLayer(), vectorLayer)
        self.assertTrue(dock.attributeTableWidget.mLayer == vectorLayer)

        self.showGui(dock)

    def test_attributetabledock_init_without_layer(self):
        """Test that AttributeTableDock can be initialized without a vector layer"""
        # Create dock without layer
        dock = AttributeTableDock()

        self.assertIsInstance(dock, AttributeTableDock)
        self.assertIsNone(dock.attributeTableWidget)
        self.assertIsNone(dock.vectorLayer())

    def test_setVectorLayer_after_init_without_layer(self):
        """Test that setVectorLayer works on a dock created without a layer"""
        # Create dock without layer
        dock = AttributeTableDock()
        self.assertIsNone(dock.attributeTableWidget)

        # Create a vector layer
        vectorLayer = QgsVectorLayer(landcover_polygon, 'landcover', 'ogr')
        self.assertTrue(vectorLayer.isValid())

        # Set the layer
        dock.setVectorLayer(vectorLayer)

        # Verify the widget was created
        self.assertIsNotNone(dock.attributeTableWidget)
        self.assertEqual(dock.vectorLayer(), vectorLayer)
        self.showGui(dock)

    def test_setVectorLayer(self):
        """Test that setVectorLayer replaces the old attribute table widget"""
        # Create initial vector layer
        vectorLayer1 = QgsVectorLayer(landcover_polygon, 'landcover', 'ogr')
        self.assertTrue(vectorLayer1.isValid())

        # Create the dock with first layer
        dock = AttributeTableDock(vectorLayer1)
        oldWidget = dock.attributeTableWidget

        self.assertEqual(dock.vectorLayer(), vectorLayer1)

        # Create a second vector layer
        vectorLayer2 = QgsVectorLayer('Point?crs=epsg:4326', 'points', 'memory')
        self.assertTrue(vectorLayer2.isValid())

        # Set the new layer - this should replace the old widget
        dock.setVectorLayer(vectorLayer2)

        # Verify the widget was replaced
        newWidget = dock.attributeTableWidget
        self.assertIsNot(newWidget, oldWidget)
        self.assertIsInstance(newWidget, type(oldWidget))
        self.assertEqual(dock.vectorLayer(), vectorLayer2)

    def test_setVectorLayer_in_dockarea(self):
        """Test that setVectorLayer works correctly when dock is in a DockArea"""
        da = DockArea()
        w = QMainWindow()
        w.setCentralWidget(da)

        # Create initial layer and dock
        vectorLayer1 = QgsVectorLayer(landcover_polygon, 'landcover', 'ogr')
        self.assertTrue(vectorLayer1.isValid())

        dock = AttributeTableDock(vectorLayer1)
        da.addDock(dock)

        oldWidget = dock.attributeTableWidget

        # Replace with second layer
        vectorLayer2 = QgsVectorLayer('Point?crs=epsg:4326', 'points', 'memory')
        self.assertTrue(vectorLayer2.isValid())

        dock.setVectorLayer(vectorLayer2)

        # Verify the widget was replaced
        newWidget = dock.attributeTableWidget
        self.assertIsNot(newWidget, oldWidget)

        self.showGui(w)

    def test_multiple_setVectorLayer_calls(self):
        """Test multiple layer replacements in sequence"""
        # Create initial layer
        vectorLayer1 = QgsVectorLayer(landcover_polygon, 'landcover', 'ogr')
        self.assertTrue(vectorLayer1.isValid())

        dock = AttributeTableDock(vectorLayer1)
        widget1 = dock.attributeTableWidget

        # Replace with second layer
        vectorLayer2 = QgsVectorLayer('Point?crs=epsg:4326', 'points', 'memory')
        self.assertTrue(vectorLayer2.isValid())

        dock.setVectorLayer(vectorLayer2)
        widget2 = dock.attributeTableWidget

        # Replace with third layer
        vectorLayer3 = QgsVectorLayer('Polygon?crs=epsg:4326', 'polygons', 'memory')
        self.assertTrue(vectorLayer3.isValid())

        dock.setVectorLayer(vectorLayer3)
        widget3 = dock.attributeTableWidget

        # Verify all widgets are different instances
        self.assertIsNot(widget1, widget2)
        self.assertIsNot(widget2, widget3)
        self.assertIsNot(widget1, widget3)

        # Verify layer references are updated
        self.assertEqual(dock.vectorLayer(), vectorLayer3)


if __name__ == '__main__':
    unittest.main(buffer=False)
