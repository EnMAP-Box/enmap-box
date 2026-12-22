from typing import Optional
from urllib.parse import parse_qsl

import numpy as np
from qgis.PyQt.QtCore import QObject
from qgis.core import QgsRasterLayer, QgsRectangle, QgsRasterBlockFeedback, QgsProviderMetadata, QgsProviderRegistry, \
    QgsRasterDataProvider, QgsRasterBlock, Qgis, QgsMessageLog

from enmapboxprocessing.rasterreader import RasterReader
from enmapboxprocessing.utils import Utils


class StackRasterDataProvider(QgsRasterDataProvider):
    NAME = 'StackRasterDataProvider'
    DESCRIPTION = 'stack raster data provider'

    P_Uris = 'uris'
    P_Providers = 'providers'
    P_BandSubsets = 'bandSubsets'

    PARENT = QObject()

    def __init__(self, uri: str):
        super().__init__()
        self.uri = uri
        if not uri.startswith('?'):
            raise ValueError(f"uri must start with '?', got {uri!r}")
        parameters = dict(parse_qsl(uri[1:]))

        def parseValue(value, default=None):
            if value is None:
                return default
            else:
                # B307 -
                return eval(value)  # nosec B307 # User-defined code evaluation by design

        self.uris = parseValue(parameters[self.P_Uris])
        self.bandSubsets = parseValue(parameters.get(self.P_BandSubsets), [None] * len(self.uris))
        self.providers = parseValue(parameters.get(self.P_Providers), [None] * len(self.uris))

        self.layers = []
        self.readers = []
        for uri, provider in zip(self.uris, self.providers):
            if provider is None:
                layer = QgsRasterLayer(uri, '')
            else:
                layer = QgsRasterLayer(uri, '', provider)
            reader = RasterReader(layer)
            self.layers.append(layer)
            self.readers.append(reader)
            if not layer.isValid():
                raise ValueError(f"Failed to open raster layer from URI: {uri!r}")

        for i, bandSubset in enumerate(self.bandSubsets):
            if bandSubset is None:
                self.bandSubsets[i] = range(1, self.layers[i].bandCount() + 1)

        self.bandSources = dict()
        bandNo = 1
        for ireader, bandSubset in zip(self.readers, self.bandSubsets):
            for ibandNo in bandSubset:
                self.bandSources[bandNo] = (ireader, ibandNo)
                bandNo += 1

        # TODO handle target grid
        self.provider = self.layers[0].dataProvider()
        self.reader = RasterReader(self.layers[0])

    @classmethod
    def createProvider(cls, uri, providerOptions, *args, **kwargs):
        provider = StackRasterDataProvider(uri)
        provider.setParent(cls.PARENT)  # <-- super important!
        return provider

    def description(self):
        return self.DESCRIPTION

    def name(self):
        return self.NAME

    def capabilities(self):
        return self.provider.capabilities()

    def transformCoordinates(self, *args, **kwargs):
        return self.provider.transformCoordinates(*args, **kwargs)

    def bandCount(self):
        return len(self.bandSources)

    def extent(self):
        return self.provider.extent()

    def crs(self):
        return self.provider.crs()

    def sourceDataType(self, bandNo):
        return Qgis.DataType.Float32

    def dataType(self, bandNo):
        return Qgis.DataType.Float32

    def xSize(self):
        return self.provider.xSize()

    def ySize(self):
        return self.provider.ySize()

    def isValid(self) -> bool:
        return self.provider.isValid()

    def generateBandName(self, bandNumber: int):
        ireader, ibandNo = self.bandSources[bandNumber]
        return ireader.generateBandName(ibandNo)

    def sample(self, *args, **kwargs):
        raise NotImplementedError()
        return self.provider.sample(*args, **kwargs)

    def identify(self, *args, **kwargs):
        raise NotImplementedError()
        return self.provider.identify(*args, **kwargs)

    def block(
            self, bandNo: int, boundingBox: QgsRectangle, width: int, height: int,
            feedback: QgsRasterBlockFeedback = None
    ) -> Optional[QgsRasterBlock]:

        ireader, ibandNo = self.bandSources[bandNo]
        array = ireader.arrayFromBoundingBoxAndSize(boundingBox, width, height, bandList=[ibandNo])
        maskArray = ireader.maskArray(array, [ibandNo])
        array = np.where(maskArray, array, np.nan).astype(np.float32)
        block = Utils.numpyArrayToQgsRasterBlock(array[0])
        return block

    def clone(self):
        provider = StackRasterDataProvider(self.uri)
        provider.setParent(self.PARENT)  # <-- super important!
        return provider


def register_data_provider():
    metadata = QgsProviderMetadata(
        StackRasterDataProvider.NAME,
        StackRasterDataProvider.DESCRIPTION,
        StackRasterDataProvider.createProvider
    )
    registry = QgsProviderRegistry.instance()
    registry.registerProvider(metadata)
    QgsMessageLog.logMessage(f'{StackRasterDataProvider.NAME} registered', level=Qgis.MessageLevel.Info)
