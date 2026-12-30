from math import nan, inf
from urllib.parse import urlencode

import numpy as np
from qgis.core import QgsRasterLayer

from enmapbox import initAll
from enmapbox.provider.stackrasterdataprovider import StackRasterDataProvider
from enmapbox.testing import start_app
from enmapboxprocessing.rasterreader import RasterReader
from enmapboxprocessing.testcase import TestCase

start_app()
initAll()


class TestStackRasterDataProvider(TestCase):

    def test_stackTwoSingleBandRasters(self):
        writer1 = self.rasterFromArray([[[10, 10, -99]]])
        writer1.setNoDataValue(-99, 1)
        writer1.close()

        writer2 = self.rasterFromArray([[[20, 20, -9]]])
        writer2.setNoDataValue(-9, 1)
        writer2.close()

        p = StackRasterDataProvider
        parameters = {
            p.P_Uris: [writer1.source(), writer2.source()]
        }
        uri = '?' + urlencode(parameters)
        print(uri)
        layer = QgsRasterLayer(uri, 'stack', p.NAME)

        self.assertTrue(layer.isValid())
        self.assertEqual(layer.bandCount(), 2)

        reader = RasterReader(layer)
        array = np.array(reader.array())
        self.assertEqual(np.nansum(array), 60)
