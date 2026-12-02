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

qgsApp = start_app()

initAll()
enmapBox = EnMAPBox()
enmapBox.openExampleData(mapWindows=1)

if 0:
    # ProcessingParameterCodeEditWidgetWrapper
    enmapBox.showProcessingAlgorithmDialog(
        PrepareUnsupervisedDatasetFromCodeAlgorithm().fullId(), parameters=None
    )

if 0:
    # ProcessingParameterCreationProfileWidgetWrapper
    enmapBox.showProcessingAlgorithmDialog(
        SaveRasterAsAlgorithm().fullId(), parameters=None
    )

# ProcessingParameterEstimatorCodeEditWrapper
if 0:
    # Regressor
    enmapBox.showProcessingAlgorithmDialog(
        RegressionWorkflowAlgorithm().fullId(), parameters=None
    )
if 0:
    # Classifier
    enmapBox.showProcessingAlgorithmDialog(
        ClassificationWorkflowAlgorithm().fullId(), parameters=None
    )

    # ProcessingParameterRasterMathCodeEditWidgetWrapper
if 0:
    enmapBox.showProcessingAlgorithmDialog(
        RasterMathAlgorithm().fullId(), parameters=None
    )

# ProcessingParameterSkopsFileWidgetWrapper
if 0:
    enmapBox.showProcessingAlgorithmDialog(
        ExportDatasetToFilesAlgorithm().fullId(), parameters=None
    )

# ProcessingParameterSkopsFileClassificationDatasetWidgetWrapper
if 0:
    enmapBox.showProcessingAlgorithmDialog(
        ClassificationWorkflowAlgorithm().fullId(), parameters=None
    )

# ProcessingParameterSkopsFileRegressionDatasetWidgetWrapper
if 0:
    enmapBox.showProcessingAlgorithmDialog(
        RegressionWorkflowAlgorithm().fullId(), parameters=None
    )

# ProcessingParameterSkopsFileUnsupervisedDatasetWidgetWrapper
if 1:
    enmapBox.showProcessingAlgorithmDialog(
        FitPcaAlgorithm().fullId(), parameters=None
    )

qgsApp.exec()
qgsApp = None
