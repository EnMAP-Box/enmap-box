from enmapbox import initAll
from enmapbox.gui.enmapboxgui import EnMAPBox
from enmapbox.testing import start_app
from enmapboxprocessing.algorithm.classificationworkflowalgorithm import ClassificationWorkflowAlgorithm
from enmapboxprocessing.algorithm.exportdatasettofilesalgorithm import ExportDatasetToFilesAlgorithm
from enmapboxprocessing.algorithm.fitpcaalgorithm import FitPcaAlgorithm
from enmapboxprocessing.algorithm.prepareunsuperviseddatasetfromcodealgorithm import \
    PrepareUnsupervisedDatasetFromCodeAlgorithm
from enmapboxprocessing.algorithm.rastermathalgorithm.rastermathalgorithm import RasterMathAlgorithm
from enmapboxprocessing.algorithm.regressionworkflowalgorithm import RegressionWorkflowAlgorithm
from enmapboxprocessing.algorithm.saverasterlayerasalgorithm import SaveRasterAsAlgorithm
from enmapboxprocessing.testcase import TestCase
from processing import createAlgorithmDialog
from qgis.PyQt.QtWidgets import QWidget
from qgis.core import QgsProject

qgsApp = start_app()
initAll()


class TestCustomProcessingParameterWidgets(TestCase):

    def test_standard(self):

        a = PrepareUnsupervisedDatasetFromCodeAlgorithm()

        d = createAlgorithmDialog(a)
        self.assertIsInstance(d, QWidget)

        d.show()
        d.close()

        # add the other algos here to check if they can be displayer in the standard dialog.
        QgsProject.instance().removeAllMapLayers()
        # self.dispose_widget(enmapBox.ui)

    def test_enmapbox(self):
        enmapBox = EnMAPBox()

        # we create several algos, which are using those widgets
        dialogs = []

        def getId(alg):
            return 'enmapbox:' + alg.id()

        if 1:
            # ProcessingParameterCodeEditWidgetWrapper
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(PrepareUnsupervisedDatasetFromCodeAlgorithm()), parameters=None
            ))

        if 1:
            # ProcessingParameterCreationProfileWidgetWrapper
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(SaveRasterAsAlgorithm()), parameters=None
            ))

        # ProcessingParameterEstimatorCodeEditWrapper
        if 1:
            # Regressor
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(RegressionWorkflowAlgorithm()), parameters=None
            ))
        if 1:
            # Classifier
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(ClassificationWorkflowAlgorithm()), parameters=None
            ))

            # ProcessingParameterRasterMathCodeEditWidgetWrapper
        if 1:
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(RasterMathAlgorithm()), parameters=None
            ))

        # ProcessingParameterSkopsFileWidgetWrapper
        if 1:
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(ExportDatasetToFilesAlgorithm()), parameters=None
            ))

        # ProcessingParameterSkopsFileClassificationDatasetWidgetWrapper
        if 1:
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(ClassificationWorkflowAlgorithm()), parameters=None
            ))

        # ProcessingParameterSkopsFileRegressionDatasetWidgetWrapper
        if 1:
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(RegressionWorkflowAlgorithm()), parameters=None
            ))

        # ProcessingParameterSkopsFileUnsupervisedDatasetWidgetWrapper
        if 1:
            dialogs.append(enmapBox.showProcessingAlgorithmDialog(
                getId(FitPcaAlgorithm()), parameters=None
            ))

        self.showGui(enmapBox.ui)
        # for d in dialogs:
        #    d.close()
        enmapBox.close()
        # self.dispose_widget(enmapBox.ui)
