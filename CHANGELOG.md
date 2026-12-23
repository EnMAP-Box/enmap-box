# CHANGELOG

## Version 4.0.1 (2026-12-23)

* fixed import of spectral profiles
* EnMAP-Box can be opened from CLI with source files
* conda environment files exclude user site-lib by default
* improved attribute reading of spectral profiles from EcoSIS CSV files

## Version 4.0.0 (2026-12-10)

This release was tested under QGIS 4.2. and 4.4 (latest release).

In a major effort, we enabled the EnMAP-Box code to run with QGIS4 and Qt6 (e.g.
[#1146](https://github.com/EnMAP-Box/enmap-box/issues/1146),
[#1555](https://github.com/EnMAP-Box/enmap-box/issues/1555),
[#1485](https://github.com/EnMAP-Box/enmap-box/issues/1485),
[#796](https://github.com/EnMAP-Box/enmap-box/issues/796)).
The last release that runs with QGIS 3.44 is EnMAP-Box 3.17

### New Features

* Improved support for raster datasets with spectral information
* Add "visualize layer profile" shortcuts [#1534](https://github.com/EnMAP-Box/enmap-box/issues/1534)
* Suggestions to revise conda environment files [#1473](https://github.com/EnMAP-Box/enmap-box/issues/1473)
* Open spectral profile views by drag & drop of speclibs [#1501](https://github.com/EnMAP-Box/enmap-box/issues/1501)
* Increase spectral profile editor widget size [#1509](https://github.com/EnMAP-Box/enmap-box/issues/1509)
* Add Spectral Surface Plotting tool [#1561](https://github.com/EnMAP-Box/enmap-box/issues/1561)
* EnMAP-Box Settings dialog [#72](https://github.com/EnMAP-Box/enmap-box/issues/72)
* Remove deprecated WidgetWrapper class [#796](https://github.com/EnMAP-Box/enmap-box/issues/796)
* [Import EnMAP L2A product] support product stored in ZIP
  file [#842](https://github.com/EnMAP-Box/enmap-box/issues/842)
* Simplify EnMAP L2A import [#854](https://github.com/EnMAP-Box/enmap-box/issues/854)
* [RasterReader] add support for none-GDAL Rasters / generic QgsRasterDataProvider
  support [#857](https://github.com/EnMAP-Box/enmap-box/issues/857)
* Add algorithm for selecting a raster collection from a
  folder [#1239](https://github.com/EnMAP-Box/enmap-box/issues/1239)
* ImportSentinel2L2AAlgorithm fails to import Sentinel-2 SAFE
  zip [#1296](https://github.com/EnMAP-Box/enmap-box/issues/1296)
* Add algorithm for EnICCS - a tool for generating improved EnMAP L2A cloud and cloud shadow
  masks [#1324](https://github.com/EnMAP-Box/enmap-box/issues/1324)
* [Map View] simplify the show/hide crosshair logic [#1335](https://github.com/EnMAP-Box/enmap-box/issues/1335)
* Spectral Library Viewer - Extract Profiles from Raster [#1383](https://github.com/EnMAP-Box/enmap-box/issues/1383)
* Scale Spectral Profiles [#1459](https://github.com/EnMAP-Box/enmap-box/issues/1459)
* [Import USGS Spectral Library Version 7] support output
  sensors [#1468](https://github.com/EnMAP-Box/enmap-box/issues/1468)
* [Import USGS Spectral Library Version 7] support library child
  items [#1469](https://github.com/EnMAP-Box/enmap-box/issues/1469)
* Support QgsVectorTileLayers [#1475](https://github.com/EnMAP-Box/enmap-box/issues/1475)
* Load layer defiition files [#1481](https://github.com/EnMAP-Box/enmap-box/issues/1481)
* Allow to select QGIS project layers [#1486](https://github.com/EnMAP-Box/enmap-box/issues/1486)
* Add algorithm for styling a vector layer using a GDAL color
  table [#1500](https://github.com/EnMAP-Box/enmap-box/issues/1500)
* Add layer IDs to tooltips [#1505](https://github.com/EnMAP-Box/enmap-box/issues/1505)
* [Spectral View] improve speclib management and profile
  visualization [#1506](https://github.com/EnMAP-Box/enmap-box/issues/1506)
* [Create dataset] show warning when some/all samples are excluded because of missing
  values [#1515](https://github.com/EnMAP-Box/enmap-box/issues/1515)
* Raster Timeseries Match-up Tool [M 4.5] [#1520](https://github.com/EnMAP-Box/enmap-box/issues/1520)
* Add band slider to Multisource Multiband Color renderer [#1565](https://github.com/EnMAP-Box/enmap-box/issues/1565)
* [Spectral Surface Plotting] support data from Image Collection, data filtering and scale
  factors [#1572](https://github.com/EnMAP-Box/enmap-box/issues/1572)
* Enhancements spectral_data expression function [#1586](https://github.com/EnMAP-Box/enmap-box/issues/1586)
* [View Area] dropping a vector layer without geometry should open the Attribute
  Table [#1591](https://github.com/EnMAP-Box/enmap-box/issues/1591)
* Add import algorithm for IPERLITE L1C product [#1592](https://github.com/EnMAP-Box/enmap-box/issues/1592)

### Fixed Bugs

<details><summary>Show all (65)</summary>

* Invalid STAC outputs [#853](https://github.com/EnMAP-Box/enmap-box/issues/853)
* RuntimeError: ...\observation.tif: No such file or
  directory [#1091](https://github.com/EnMAP-Box/enmap-box/issues/1091)
* ProfileAnalyticsApp causes Segfaults [#1364](https://github.com/EnMAP-Box/enmap-box/issues/1364)
* [Profile Analytics] AttributeError: 'QgsFileWidget' object has no attribute
  'dialog' [#1376](https://github.com/EnMAP-Box/enmap-box/issues/1376)
* Duplicate entries in conda environment files. [#1378](https://github.com/EnMAP-Box/enmap-box/issues/1378)
* EnMAP-Box 3.17.1 - colorama package is missing [#1381](https://github.com/EnMAP-Box/enmap-box/issues/1381)
* EnMAP-Box does not open ENVI .bsq files [#1382](https://github.com/EnMAP-Box/enmap-box/issues/1382)
* [Classification workflow (deprecated)] ImportError: cannot import name 'EnviSpectralLibraryIO' from
  'enmapbox.qgispluginsupport.qps.speclib.io.envi' [#1384](https://github.com/EnMAP-Box/enmap-box/issues/1384)
* Scikit-learn 1.8 'CatBoostRegressor' object has no attribute '__sklearn_tags__
  '. [#1388](https://github.com/EnMAP-Box/enmap-box/issues/1388)
* Export spectral profiles default speclib [#1401](https://github.com/EnMAP-Box/enmap-box/issues/1401)
* ERROR 5: : GDALDataset::GetRasterBand(5) - Illegal band # makes QGIS crash if enmap-box plugin is
  installed [#1408](https://github.com/EnMAP-Box/enmap-box/issues/1408)
* [Raster Layer Styling] displaying no data bands is crashing
  Python [#1422](https://github.com/EnMAP-Box/enmap-box/issues/1422)
* AttributeError: 'SpectralLibraryDock' object has no attribute
  'docks' [#1430](https://github.com/EnMAP-Box/enmap-box/issues/1430)
* Spectral Library Plot, KeyError: '-1' [#1431](https://github.com/EnMAP-Box/enmap-box/issues/1431)
* AttributeError: 'ProfileVisualizationGroup' object has no attribute
  'name' [#1433](https://github.com/EnMAP-Box/enmap-box/issues/1433)
* Show datasource tooltip [#1434](https://github.com/EnMAP-Box/enmap-box/issues/1434)
* [Raster Layer Styling] stretching range not correctly
  initialized [#1435](https://github.com/EnMAP-Box/enmap-box/issues/1435)
* Map Linking on center [#1436](https://github.com/EnMAP-Box/enmap-box/issues/1436)
* No module named 'PyQt5.QtWebKitWidgets' [#1444](https://github.com/EnMAP-Box/enmap-box/issues/1444)
* Spectral Library Viewer: Unable to show raster layer bands, layer not
  set [#1446](https://github.com/EnMAP-Box/enmap-box/issues/1446)
* Importing enpt leads to Fatal Python error: Segmentation
  fault [#1447](https://github.com/EnMAP-Box/enmap-box/issues/1447)
* BatchDialog error [#1450](https://github.com/EnMAP-Box/enmap-box/issues/1450)
* [Spectral View] GeoJSON library not visualized correctly [#1452](https://github.com/EnMAP-Box/enmap-box/issues/1452)
* [Create classification dataset (from categorized spectral library)] ValueError: Null geometry cannot be converted to a
  point. [#1454](https://github.com/EnMAP-Box/enmap-box/issues/1454)
* Spectral Library import of EcoSIS csv file fails to import
  metadata [#1457](https://github.com/EnMAP-Box/enmap-box/issues/1457)
* Import USGS Spectral Library 07 - NIC4 Nicolet has wrong wavelength
  values [#1466](https://github.com/EnMAP-Box/enmap-box/issues/1466)
* No module named 'PyQt5.QtWebKitWidgets' [#1485](https://github.com/EnMAP-Box/enmap-box/issues/1485)
* Spectral Index Explorer - low contrast [#1490](https://github.com/EnMAP-Box/enmap-box/issues/1490)
* RasterLayerStylingPanel AttributeError: 'QgsSingleBandGrayRenderer' object has no attribute
  'redContrastEnhancement' [#1492](https://github.com/EnMAP-Box/enmap-box/issues/1492)
* RasterLayerStyling Panel changes color stretch without being (t)asked
  for [#1494](https://github.com/EnMAP-Box/enmap-box/issues/1494)
* Spectral Index Explorer - Memory Overload [#1499](https://github.com/EnMAP-Box/enmap-box/issues/1499)
* [Land Cover Change Statistics] layers not selectable [#1512](https://github.com/EnMAP-Box/enmap-box/issues/1512)
* [Spectral Profile Sources] removed sources are still
  visible [#1517](https://github.com/EnMAP-Box/enmap-box/issues/1517)
* EnMAP-Box "Light" is broken [#1518](https://github.com/EnMAP-Box/enmap-box/issues/1518)
* NameError: name 'qgisMainApp' is not defined [#1541](https://github.com/EnMAP-Box/enmap-box/issues/1541)
* [MultiSourceMultiBandColorRenderer] min-max parameters are not updating
  correctly [#1553](https://github.com/EnMAP-Box/enmap-box/issues/1553)
* AttributeError: 'QgsRasterLayer' object has no attribute 'geometryType' in drag &
  drop [#1562](https://github.com/EnMAP-Box/enmap-box/issues/1562)
* [map view cross hair style] size option not working
  correctly [#1574](https://github.com/EnMAP-Box/enmap-box/issues/1574)
* [map view cross hair style] gap option not working
  correctly [#1575](https://github.com/EnMAP-Box/enmap-box/issues/1575)
* [Spectral View] import spectral profiles gives error [#1577](https://github.com/EnMAP-Box/enmap-box/issues/1577)
* [Spectral view] add profiles menu not showing [#1578](https://github.com/EnMAP-Box/enmap-box/issues/1578)
* [Processing Toolbox] not working [#1579](https://github.com/EnMAP-Box/enmap-box/issues/1579)
* [Spectral Profile Sources] list of target speclibs not
  visible [#1581](https://github.com/EnMAP-Box/enmap-box/issues/1581)
* [Text View] Save As not working correctly [#1582](https://github.com/EnMAP-Box/enmap-box/issues/1582)
* [Text View] missing title bar [#1583](https://github.com/EnMAP-Box/enmap-box/issues/1583)
* [Cursor Location Values] changing CRS crashes Python [#1584](https://github.com/EnMAP-Box/enmap-box/issues/1584)
* [Cursor Location Values] point feature values are not
  shown [#1585](https://github.com/EnMAP-Box/enmap-box/issues/1585)
* Context menu not working [#1588](https://github.com/EnMAP-Box/enmap-box/issues/1588)
* Deselect seleted features tool button not working [#1589](https://github.com/EnMAP-Box/enmap-box/issues/1589)
* Draw new feature not working [#1590](https://github.com/EnMAP-Box/enmap-box/issues/1590)
* [processing] missing parameters and RuntimeError: wrapped C/C++ object of type [...] has been
  deleted [#1599](https://github.com/EnMAP-Box/enmap-box/issues/1599)
* [Add subdatasets] TypeError: argument should be a str or an os.PathLike object where __fspath__ returns a str, not
  'QgsProviderSublayerDetails' [#1600](https://github.com/EnMAP-Box/enmap-box/issues/1600)
* [Map View] adding point features in shapefile not working [#1602](https://github.com/EnMAP-Box/enmap-box/issues/1602)
* [EnPT] gives ModuleNotFoundError: No module named
  'processing.gui.AlgorithmDialog' [#1603](https://github.com/EnMAP-Box/enmap-box/issues/1603)
* [EnSoMAP] gives ModuleNotFoundError: No module named
  'PyQt6.Qt' [#1604](https://github.com/EnMAP-Box/enmap-box/issues/1604)
* [Spectral View] default speclib in created but not used [#1607](https://github.com/EnMAP-Box/enmap-box/issues/1607)
* [Spectral View] profile styling not working correctly [#1608](https://github.com/EnMAP-Box/enmap-box/issues/1608)
* [Spectral View] clear profile selection not working
  correctly [#1609](https://github.com/EnMAP-Box/enmap-box/issues/1609)
* [Map View] ImportError: cannot import name 'MapDock' from
  'enmapbox.gui.dataviews.docks' [#1611](https://github.com/EnMAP-Box/enmap-box/issues/1611)
* [Spectral Processing] running algorithms multiple times can lead to execution failed
  error [#1615](https://github.com/EnMAP-Box/enmap-box/issues/1615)
* [Spectral Processing] restored output names are
  incorrectly [#1617](https://github.com/EnMAP-Box/enmap-box/issues/1617)
* [Spectral Processing] raster math algo not working (no data sources
  visible) [#1618](https://github.com/EnMAP-Box/enmap-box/issues/1618)
* [Map View] select features by polygon not working [#1621](https://github.com/EnMAP-Box/enmap-box/issues/1621)
* [Data Views] singleband pseudocolor rendering not working [#1631](https://github.com/EnMAP-Box/enmap-box/issues/1631)
* [Layer Properties] predefined band combination combobox is
  empty [#1633](https://github.com/EnMAP-Box/enmap-box/issues/1633)

</details>

## Version 3.17.9 (2026-09-02)

* Fixes drag and drop of raster layers onto an empty EnMAP-Box
  ([#1562](https://github.com/EnMAP-Box/enmap-box/issues/1562))
* Fixes import of Spectral Evolution *.sed files ([qps #227](https://github.com/EnMAP-Box/qgispluginsupport/issues/227))
* Improved reading of time stamps in SED and SVC files
* Spectral Processing dialog can read virtual layers. This allows, for example, using the `Create Spectral Indices`
  algorithm on spectral libraries.

## Version 3.17.8 (2026-08-03)

* Fixes the 'RasterInterfaceCapabilities' has no attribute 'Size'
  error [qps #225](https://github.com/EnMAP-Box/qgispluginsupport/issues/223)

## Version 3.17.7 (2026-05-29)

* Added short-cuts to visualize raster layer profiles in spectral views
  ([#1534](https://github.com/EnMAP-Box/enmap-box/issues/1534))
* Fixed band statistics dialog ([#1513](https://github.com/EnMAP-Box/enmap-box/issues/1513))
* Tooltips related to map layers show the layer id ([#1505](https://github.com/EnMAP-Box/enmap-box/issues/1505))
* Fixed text color in spectral profile source panel
* Added button to enable/disable the crosshair in all maps ([#1335](https://github.com/EnMAP-Box/enmap-box/issues/1335))
* Fixed Sentinel-2 L2A wavelength ([#1532](https://github.com/EnMAP-Box/enmap-box/issues/1530))
* Update conda environments ([1518](https://github.com/EnMAP-Box/enmap-box/issues/1518))

## Version 3.17 (2025-11-09)

_This release was tested under QGIS 3.40 (LTR) and 3.44 (latest release)._

### New Features

* EnMAP-Box opens Tanager \*.h5 files and reads wavelength information
* Separate QgsProjects: EnMAP-Box widgets now show layers that are opened in EnMAP-Box only
* Revisited start of processing algorithms
* If started from EnMAP-Box, the results returned from QGIS Processing Algorithms are added directly to the EnMAP-Box,
  keeping the QGIS Project clean
* A new dialog allows selecting layers from the main QGIS to be added as data sources
  ([#1487](https://github.com/EnMAP-Box/enmap-box/pull/1487))
* Added support for vector tile layers ([#860](https://github.com/EnMAP-Box/enmap-box/issues/860))

#### Spectral Library Viewer

The Spectral Library Viewer and the I/O for external spectral library formats have been completely redesigned (qps
issues [100](https://github.com/EnMAP-Box/qgispluginsupport/issues/100) and
[113](https://github.com/EnMAP-Box/qgispluginsupport/issues/113):

* Faster reading and visualization of spectral profiles
* A single viewer can visualize profiles from different vector layers
* Added interactive legend that allows hiding / showing single profiles
* Added profile statistics, e.g. mean and stddev profiles
* Import and export of spectral profiles has been completely revised and is now implemented as QGIS Processing
  Algorithms (see below)
* Supports import of ECOSTRESS data
* New "Data" field allows modifying x and y values, e.g., to scale profile
  values [#1459](https://github.com/EnMAP-Box/enmap-box/issues/1459)
* Fixed several visual glitches in the plot settings and profile source trees (text colors, sizes)
* Attribute table, form view: JSON viewer shows list values in one line, fixed saving and loading of changed profile
  data
* Vector sources can be dropped from data-source panel onto the spectral library
  viewer [#1501](https://github.com/EnMAP-Box/enmap-box/issues/1501)
* Increase the minimum size of spectral profile editor
  widgets [#1509](https://github.com/EnMAP-Box/enmap-box/issues/1509)

#### Applications

* [Spectral Index Explorer] overhaul the Spectral Index Creator and make it an EO4Q
  app [#1199](https://github.com/EnMAP-Box/enmap-box/issues/1199)
* [EnSoMAP] Add new “SOC Index: R478/ (R659*R546)” [#1250](https://github.com/EnMAP-Box/enmap-box/issues/1250)

#### Processing Algorithms

* [Analysis ready data] add algorithm for raster aggregation [#957](https://github.com/EnMAP-Box/enmap-box/issues/957)
* [Analysis ready data] add algorithm for EnMAP L2A raster
  tiling [#1159](https://github.com/EnMAP-Box/enmap-box/issues/1159)
* [Classification/Regression accuracy report] add data sources to
  report [#1177](https://github.com/EnMAP-Box/enmap-box/issues/1177)
* [Aggregate raster layers] improve performance [#1231](https://github.com/EnMAP-Box/enmap-box/issues/1231)
* [Aggregate raster layers] support external masks [#1233](https://github.com/EnMAP-Box/enmap-box/issues/1233)
* [Create mask raster layer] add support for in-memory
  output [#1237](https://github.com/EnMAP-Box/enmap-box/issues/1237)
* [Save raster layer as] add support for layer with non-GDAL
  provider [#1248](https://github.com/EnMAP-Box/enmap-box/issues/1248)
* Added *Import Spectral Profiles*
* Added *Export Spectral Profiles*
* Added *Extract Spectral Profiles from raster layer*

#### Miscellaneous

* [Changelog] add support for manual editing [#1119](https://github.com/EnMAP-Box/enmap-box/issues/1119)
* [Class Fraction/Probability Renderer] match categories by name when pasting a
  style  [#1178](https://github.com/EnMAP-Box/enmap-box/issues/1178)
* Add algorithm for converting absolute filenames into relative filenames inside a
  VRT [#1195](https://github.com/EnMAP-Box/enmap-box/issues/1195)
* [Testdata] add support for testdata management in stand-alone
  QGIS [#1227](https://github.com/EnMAP-Box/enmap-box/issues/1227)
* Update HTML report style [#1247](https://github.com/EnMAP-Box/enmap-box/issues/1247)
* Use EnMAPBox.project () [#1272](https://github.com/EnMAP-Box/enmap-box/issues/1272)
* [Spectral View] can't create a new and empty spectral view [#1310](https://github.com/EnMAP-Box/enmap-box/issues/1310)
* [Spectral View] deactivated candidate profile is still
  displayed [#1330](https://github.com/EnMAP-Box/enmap-box/issues/1330)
* Unified config files [#1332](https://github.com/EnMAP-Box/enmap-box/issues/1332)

### Fixed Bugs

<details><summary>Show all (48)</summary>

* [Data sources] Drag & Drop of temporary vector layers not
  working [#877](https://github.com/EnMAP-Box/enmap-box/issues/877)
* [SpectralLibraryUtils] SpectralLibraryUtils.writeToSource crashes, when using *.geojson
  filenames [#926](https://github.com/EnMAP-Box/enmap-box/issues/926)
* GDAL Metadata widget: Paste option is always greyed [#1059](https://github.com/EnMAP-Box/enmap-box/issues/1059)
* Import of USGS Spectral Library Version 7 failed [#1094](https://github.com/EnMAP-Box/enmap-box/issues/1094)
* [Regression-based Unmixing] fails to save output files as
  .bsq [#1134](https://github.com/EnMAP-Box/enmap-box/issues/1134)
* [Scatter Plot] AttributeError: 'NoneType' object has no attribute '
  mapSettings' [#1141](https://github.com/EnMAP-Box/enmap-box/issues/1141)
* [CI] TestPrepareRegressionDatasetFromContinuousVectorAlgorithm.test_excludeBadBands fails with AssertionError: 218 !=
  0 [#1153](https://github.com/EnMAP-Box/enmap-box/issues/1153)
* Test_TranslateRasterAlgorithm fails with: assert outGdalDataset is not
  None [#1156](https://github.com/EnMAP-Box/enmap-box/issues/1156)
* [Import Sentinel-2 L2A product] missing CRS [#1163](https://github.com/EnMAP-Box/enmap-box/issues/1163)
* Error Importing L2A EnMAP file, when Windows Path is too
  long [#1166](https://github.com/EnMAP-Box/enmap-box/issues/1166)
* [Profile Analytics] UDF error messages aren't printed
  correctly [#1188](https://github.com/EnMAP-Box/enmap-box/issues/1188)
* Error executing python [#1200](https://github.com/EnMAP-Box/enmap-box/issues/1200)
* Raster Layer Styling does not read tanager wavelengths [#1208](https://github.com/EnMAP-Box/enmap-box/issues/1208)
* Drag & Drop Tanager .h5 file fails [#1209](https://github.com/EnMAP-Box/enmap-box/issues/1209)
* ENVI spectra library reading: GDAL_VRT_RAWRASTERBAND_ALLOWED_SOURCE GDAL
  3.12+ [#1214](https://github.com/EnMAP-Box/enmap-box/issues/1214)
* PyPI Package Info: unable to disable missing package warning for enpt-enmapbox
  app [#1221](https://github.com/EnMAP-Box/enmap-box/issues/1221)
* Dependency list requires updating [#1224](https://github.com/EnMAP-Box/enmap-box/issues/1224)
* [Data Sources panel] in-memory output layer not correctly
  opened [#1226](https://github.com/EnMAP-Box/enmap-box/issues/1226)
* EnMap-Plugin fails to load on macOS QGIS 3.40.5 –
  Bratislava [#1236](https://github.com/EnMAP-Box/enmap-box/issues/1236)
* [Classification workflow] AssertionError: empty strata detected: {1, 2, 3,
  4} [#1240](https://github.com/EnMAP-Box/enmap-box/issues/1240)
* Another value error in raster layer styling panel [#1245](https://github.com/EnMAP-Box/enmap-box/issues/1245)
* Tanager Core Imagery Sample raises exception [#1257](https://github.com/EnMAP-Box/enmap-box/issues/1257)
* [PyPi Package Info] don't show a warning for missing packages, which aren't included in the
  requirements_osgeo4w.txt [#1258](https://github.com/EnMAP-Box/enmap-box/issues/1258)
* RasterReader fails to read Tanager wavelength information [#1259](https://github.com/EnMAP-Box/enmap-box/issues/1259)
* ImportEnmapL2AAlgorithm can't deal with "_COG.TIF" for Level2A EnMap Data from DLR Geoservice
  STAC [#1260](https://github.com/EnMAP-Box/enmap-box/issues/1260)
* Import EnMAP L2A product [#1262](https://github.com/EnMAP-Box/enmap-box/issues/1262)
* [CI] test_SpectralResamplingByWavelengthAndFwhmAlgorithm: AssertionError: -36108144.0 != np.float32
  (-3.610814e+07) [#1266](https://github.com/EnMAP-Box/enmap-box/issues/1266)
* Test_ConvexHullAlgorithm fail [#1267](https://github.com/EnMAP-Box/enmap-box/issues/1267)
* MaskRasterDataProvider causes SegFaults [#1268](https://github.com/EnMAP-Box/enmap-box/issues/1268)
* RasterLayerStyling Panel causes QGIS crash by segfault [#1271](https://github.com/EnMAP-Box/enmap-box/issues/1271)
* [CI] test_CreateMaskAlgorithm.py several tests fail [#1276](https://github.com/EnMAP-Box/enmap-box/issues/1276)
* Several apps define a QDockWidget inside the UI file but refer to it as a QgsDockWidget in the PY
  file [#1283](https://github.com/EnMAP-Box/enmap-box/issues/1283)
* Sensor Import Panel fails on Linux & macOS [#1295](https://github.com/EnMAP-Box/enmap-box/issues/1295)
* [Processing] AttributeError: 'NoneType' object has no attribute '
  mapTool' [#1300](https://github.com/EnMAP-Box/enmap-box/issues/1300)
* [Processing] layer list shows old layers, which aren't available
  anymore [#1301](https://github.com/EnMAP-Box/enmap-box/issues/1301)
* Raster Band stacking fails to stack Sentinel-2 bands [#1302](https://github.com/EnMAP-Box/enmap-box/issues/1302)
* [Profile Analytics] RecursionError: maximum recursion depth
  exceeded [#1309](https://github.com/EnMAP-Box/enmap-box/issues/1309)
* [Data Sources] the node to the actual speclib is missing [#1311](https://github.com/EnMAP-Box/enmap-box/issues/1311)
* [Profile Analytics] AttributeError: 'SpectralLibraryDock' object has no attribute '
  speclib' [#1323](https://github.com/EnMAP-Box/enmap-box/issues/1323)
* Candidate profiles aren't plotted correctly in second Spectral
  View [#1325](https://github.com/EnMAP-Box/enmap-box/issues/1325)
* Candidate profile not plotted correctly and profile wrongly added to source (edits file on
  disk) [#1326](https://github.com/EnMAP-Box/enmap-box/issues/1326)
* [Spectral View] deactivated candidate profile is still
  displayed [#1330](https://github.com/EnMAP-Box/enmap-box/issues/1330)
* [Spectral View] default candidate profile style changes after adding new
  visualization [#1331](https://github.com/EnMAP-Box/enmap-box/issues/1331)
* Plugin metadata.txt about text [#1333](https://github.com/EnMAP-Box/enmap-box/issues/1333)
* Remove closed dock instances [#1336](https://github.com/EnMAP-Box/enmap-box/issues/1336)
* Raster Layer Styling panel fails to initialize slider
  positions [#1339](https://github.com/EnMAP-Box/enmap-box/issues/1339)
* [Spectral View] when adding a feature in a visualized speclib, the plot is not
  updated [#1345](https://github.com/EnMAP-Box/enmap-box/issues/1345)
* Processing algorithm CLI help text contain HTML tags [#1348](https://github.com/EnMAP-Box/enmap-box/issues/1348)
* ENVI BSQ files can be opened by drag and drop [#1382](https://github.com/EnMAP-Box/enmap-box/issues/1382)
* [Spectral View] fixed extraction of profiles from raster
  image [#1383](https://github.com/EnMAP-Box/enmap-box/issues/1383)
* [Spectral View] export spectral profiles uses current speclib and field as default
  input [#1401](https://github.com/EnMAP-Box/enmap-box/issues/1401)
* [Spectral View] profile candidates get also shown when selected-features-only mode is activated
* Vector layer properties dialag: activated the button to start / stop the editing
  mode [#1489](https://github.com/EnMAP-Box/enmap-box/issues/1489)
* Fixed a bug that occured on Linux native installations on moving of map views

</details>

## Version 3.16 (2025-03-24)

_This release was tested under QGIS 3.40 (LTR) and 3.42 (latest release)._

### New Features

#### Applications

* Add application for semantic segmentation via deep
  learning [#1068](https://github.com/EnMAP-Box/enmap-box/issues/1068)

#### Data / Metadata Model

* [RasterReader] support raster data reading with on-the-fly
  reprojection [#1005](https://github.com/EnMAP-Box/enmap-box/issues/1005)
* [RasterReader] support raster band level CENTRAL_WAVELENGTH_UM and FWHM_UM metadata in the GDAL IMAGERY
  domain [#1078](https://github.com/EnMAP-Box/enmap-box/issues/1078)

#### Processing Algorithms

* [Create spectral indices] support indices specified by JSON
  file [#988](https://github.com/EnMAP-Box/enmap-box/issues/988)
* [Create spectral indices] add soil organic carbon index [#1009](https://github.com/EnMAP-Box/enmap-box/issues/1009)

#### Miscellaneous

* [Import Spectral Profiles] add support for Spectra Vista Corp-SVC Field
  Spectrometers [#662](https://github.com/EnMAP-Box/enmap-box/issues/662)
* Add QLabel that scales pixmaps while keeping aspect ration [#1114](https://github.com/EnMAP-Box/enmap-box/issues/1114)

### Fixed Bugs

<details><summary>Show all (7)</summary>

* Error in yml file for conda environment [#1010](https://github.com/EnMAP-Box/enmap-box/issues/1010)
* [Classification layer accuracy report] KeyError: '
  accuracy' [#1070](https://github.com/EnMAP-Box/enmap-box/issues/1070)
* [Spectral View] saving spectral library modification breaks profile plot in editor
  widget [#1080](https://github.com/EnMAP-Box/enmap-box/issues/1080)
* Cannot open true color a file [#1088](https://github.com/EnMAP-Box/enmap-box/issues/1088)
* Removed dependency on gdal.const.DMD_CREATIONFIELDDATASUBTYPES #858,
  #886, [#986](https://github.com/EnMAP-Box/enmap-box/issues/986) [#843](https://github.com/EnMAP-Box/enmap-box/issues/843)

* Fixed copy & paste of layer rendering styles [#qps 86](https://github.com/EnMAP-Box/qgispluginsupport/issues/86)

* Typeguard version 3+ is not
  supported [#430](https://github.com/EnMAP-Box/enmap-box/issues/430) [#398](https://github.com/EnMAP-Box/enmap-box/issues/398) [#455](https://github.com/EnMAP-Box/enmap-box/issues/455) [#789](https://github.com/EnMAP-Box/enmap-box/issues/789) [#1096](https://github.com/EnMAP-Box/enmap-box/issues/1096)
    * typeguard v3+ has severe performance problems
    * freezed typeguard to v2.13.3 and shipped as enmapbox.typeguard

</details>

## Version 3.15 (2024-10-11)

_This release was tested under QGIS 3.34 (LTR) and 3.38 (latest release)._

### New Features

#### Applications

* Add algorithm and interactive tool for plotting trajectories of land cover change over time via Sankey
  plot [#924](https://github.com/EnMAP-Box/enmap-box/issues/924)

#### Data / Metadata Model

* Support temporal metadata provided by 'time' dimension in NetCDF
  files [#906](https://github.com/EnMAP-Box/enmap-box/issues/906)
* Support temporal metadata provided by .aux.json files created with R-cran terra
  package [#907](https://github.com/EnMAP-Box/enmap-box/issues/907)

#### GUI

* [Data Views] add "Apply mask" option to the raster layer context
  menu [#942](https://github.com/EnMAP-Box/enmap-box/issues/942)

#### Processing Algorithms

* Import USGS ASCII Speclib [#302](https://github.com/EnMAP-Box/enmap-box/issues/302)
* Add import algorithms for Planet Scope products [#492](https://github.com/EnMAP-Box/enmap-box/issues/492)
* [Classification workflow] support OOB validation [#910](https://github.com/EnMAP-Box/enmap-box/issues/910)
* [Create classification/regression/unsupervised dataset] store sample locations inside a dataset if
  available [#911](https://github.com/EnMAP-Box/enmap-box/issues/911)
* [Classification workflow] add "classification layer accuracy and area report"
  output [#912](https://github.com/EnMAP-Box/enmap-box/issues/912)
* Implement "Create spectral library (from classification dataset)
  " [#917](https://github.com/EnMAP-Box/enmap-box/issues/917)
* Add algorithm and interactive tool for plotting trajectories of land cover change over time via Sankey
  plot [#924](https://github.com/EnMAP-Box/enmap-box/issues/924)
* Add algorithms for creating spectral library from classification/regression
  dataset [#931](https://github.com/EnMAP-Box/enmap-box/issues/931)
* [Raster layer bounding polygon] add option for convex hull [#950](https://github.com/EnMAP-Box/enmap-box/issues/950)
* [Analysis ready data] add algorithm for raster tiling [#953](https://github.com/EnMAP-Box/enmap-box/issues/953)
* Add "Aggregate raster layers" algorithm [#956](https://github.com/EnMAP-Box/enmap-box/issues/956)
* Add algorithm for creating a raster mask [#959](https://github.com/EnMAP-Box/enmap-box/issues/959)
* [Import EnMAP L2A product] support L2A Analysis Ready Data from Geoservice /
  EOLAB [#973](https://github.com/EnMAP-Box/enmap-box/issues/973)
* [Import EnMAP L2A product] derive bad band information from metadata
  file [#974](https://github.com/EnMAP-Box/enmap-box/issues/974)
* In all algorithms with VRT raster output, also support GTiff and ENVI
  outputs [#977](https://github.com/EnMAP-Box/enmap-box/issues/977)

#### Miscellaneous

* Implement auto-generated changelog [#938](https://github.com/EnMAP-Box/enmap-box/issues/938)
* Update script conda environments [#951](https://github.com/EnMAP-Box/enmap-box/issues/951)

### Fixed Bugs

<details><summary>Show all (9)</summary>

* Save current profiles on CTRL+S [#871](https://github.com/EnMAP-Box/enmap-box/issues/871)
* [Spectral resampling] EMIT sensor is missing [#891](https://github.com/EnMAP-Box/enmap-box/issues/891)
* [Classification layer accuracy and area report (for simple random sampling)] wrong confidence intervals for area
  estimates [#909](https://github.com/EnMAP-Box/enmap-box/issues/909)
* Regression based unmixing | problem with implementation of
  LinearSVR [#967](https://github.com/EnMAP-Box/enmap-box/issues/967)
* [Regression-based unmixing] _catboost.CatBoostError: Expected callable object or stream-like
  object [#980](https://github.com/EnMAP-Box/enmap-box/issues/980)
* [changelog] fix collapsable section for issues [#990](https://github.com/EnMAP-Box/enmap-box/issues/990)
* [Location Browser] requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char
  0) [#1017](https://github.com/EnMAP-Box/enmap-box/issues/1017)
* [Import XYZ product] performance issue with scaled reflectance
  raster [#1028](https://github.com/EnMAP-Box/enmap-box/issues/1028)
* [Classification layer accuracy report] confusion matrix layout is
  wrong/transposed [#1055](https://github.com/EnMAP-Box/enmap-box/issues/1055)

</details>

## Version 3.14 (2024-04-11)

_This release was tested under QGIS 3.34 (LTR) and 3.36 (latest release)._

### New Features

#### Applications

* [Profile Analytics] allow aggregated Z-Profiles using a selected
  feature-geometry [#261](https://github.com/EnMAP-Box/enmap-box/issues/261)
* [GDAL Metadata] rename "Range" band property to "Wavelength
  Range" [#757](https://github.com/EnMAP-Box/enmap-box/issues/757)

#### Data / Metadata Model

* Add support for STAC-like metadata sidecar files [#753](https://github.com/EnMAP-Box/enmap-box/issues/753)
* [RasterWriter] dump all metadata into the *.stac.json sidecar file on object
  destruction [#768](https://github.com/EnMAP-Box/enmap-box/issues/768)

#### GUI

* [Tools > Developers menu] add "Open Plugin Directory" button [#666](https://github.com/EnMAP-Box/enmap-box/issues/666)
* Plot variance vs. components in PCA [#668](https://github.com/EnMAP-Box/enmap-box/issues/668)
* [Data Sources panel] improve support for "Open in Explorer" option for vector
  sources [#678](https://github.com/EnMAP-Box/enmap-box/issues/678)
* [Spectral View] better support for vector-layers without proper QML sidecar
  file [#755](https://github.com/EnMAP-Box/enmap-box/issues/755)
* [Spectral View] add option/dialog for check/uncheck individual fields to be interpreted as SpectralProfile
  fields [#758](https://github.com/EnMAP-Box/enmap-box/issues/758)
* [Spectral View] find SpectralProfile attributes
  automatically [#778](https://github.com/EnMAP-Box/enmap-box/issues/778)

#### Processing Algorithms

* [ClassificationWorkflowAlgorithm] make input raster optional [#631](https://github.com/EnMAP-Box/enmap-box/issues/631)
* Add algorithm for deriving the bounding polygon of a raster
  layer [#634](https://github.com/EnMAP-Box/enmap-box/issues/634)
* [Import XYZ product] set default style to TrueColor [#635](https://github.com/EnMAP-Box/enmap-box/issues/635)
* Implement processing algorithm for exporting classification dataset into FORCE text file
  formats [#664](https://github.com/EnMAP-Box/enmap-box/issues/664)
* [Sample raster layer values algo] add "Skip no data pixel"
  option [#682](https://github.com/EnMAP-Box/enmap-box/issues/682)
* [Class fraction layer from categorized vector layer] also support the raster case in the same
  algo [#702](https://github.com/EnMAP-Box/enmap-box/issues/702)
* Add algorithm for scaling/converting raster data [#765](https://github.com/EnMAP-Box/enmap-box/issues/765)
* [Create classification dataset (from categorized spectral library)] add option for excluding bad
  bands [#766](https://github.com/EnMAP-Box/enmap-box/issues/766)
* [Spectral resampling (to wavelength)] add option for selecting the nearest
  wavelength [#801](https://github.com/EnMAP-Box/enmap-box/issues/801)
* [Classification layer accuracy and area report] add support for non-matching category
  names [#845](https://github.com/EnMAP-Box/enmap-box/issues/845)

#### Miscellaneous

* [Scripts/EnFireMAP] add script for sampling point data from data
  cube [#681](https://github.com/EnMAP-Box/enmap-box/issues/681)
* Split and restructure the requirement.txt file by operating system and Python
  environment [#701](https://github.com/EnMAP-Box/enmap-box/issues/701)

### Fixed Bugs

<details><summary>Show all (38)</summary>

* [GEE Time Series Explorer] AttributeError: 'GeeTemporalProfileDockWidget' object has no attribute '
  onDownloadLayerProfilesClicked' [#691](https://github.com/EnMAP-Box/enmap-box/issues/691)
* Splash screen not showing up on EnMAP-Box startup [#714](https://github.com/EnMAP-Box/enmap-box/issues/714)
* Error in executing EnPT - EnMAP Processing Tool (v0.7.6) for Level-1B to Level-2A
  conversion [#719](https://github.com/EnMAP-Box/enmap-box/issues/719)
* Trouble with numba>=0.57 [#735](https://github.com/EnMAP-Box/enmap-box/issues/735)
* [Data Views] spectral view layer legend not correctly
  updated [#737](https://github.com/EnMAP-Box/enmap-box/issues/737)
* [Spectral View] "Automatically pan to current feature" in isn't working in Form
  View [#750](https://github.com/EnMAP-Box/enmap-box/issues/750)
* [Layer Properties > GDAL Metadata] copy&paste wavelength values from ENVI Header to Band Metadata table isn't
  working [#754](https://github.com/EnMAP-Box/enmap-box/issues/754)
* Error from decorrelationstretchdialog.py : MinMaxScaler must be an instance of 'tuple'. Got [0, 255]
  instead [#771](https://github.com/EnMAP-Box/enmap-box/issues/771)
* After stop vector editing, the "Add point feature" map tool is still
  shown [#774](https://github.com/EnMAP-Box/enmap-box/issues/774)
* [Cursor location values panel] category color and name isn't shown for last
  category [#775](https://github.com/EnMAP-Box/enmap-box/issues/775)
* [Classification layer accuracy and area report] layer styling is set back to
  default [#776](https://github.com/EnMAP-Box/enmap-box/issues/776)
* Test runs locally but fails in CI  [#781](https://github.com/EnMAP-Box/enmap-box/issues/781)
* [Spectral resampling] predefined sensors are not included in the plugin
  Zip [#786](https://github.com/EnMAP-Box/enmap-box/issues/786)
* CatBoostClassifier [#790](https://github.com/EnMAP-Box/enmap-box/issues/790)
* ModuleNotFoundError:No module named 'llvmlite.llvmpy' [#791](https://github.com/EnMAP-Box/enmap-box/issues/791)
* [Spectral Processing] outputs aren't properly opened inside Data Sources panel and file locations aren't reported in
  the Log tab [#798](https://github.com/EnMAP-Box/enmap-box/issues/798)
* Spectral resampling (to Sentinel-2A and B) fails with "failed to open spectral library: 'NoneType' object has no
  attribute 'source'" [#803](https://github.com/EnMAP-Box/enmap-box/issues/803)
* MacOS installation problem: installing the plugin starts a new QGIS
  instance [#804](https://github.com/EnMAP-Box/enmap-box/issues/804)
* Avoid checks on equality of float results, use almostEqual
  instead [#813](https://github.com/EnMAP-Box/enmap-box/issues/813)
* QGIS v.3-36 problem when enabling EnMap-Box [#818](https://github.com/EnMAP-Box/enmap-box/issues/818)
* SaveLibraryAsGeoJsonAlgorithm fails to save Speclibs with MAP
  field [#823](https://github.com/EnMAP-Box/enmap-box/issues/823)
* Select Features, AsdsertionError isinstance (mode,
  QgsMapToolSelectionHandler.SelectionMode) [#827](https://github.com/EnMAP-Box/enmap-box/issues/827)
* Ensomap:  ImportError:cannot import name 'docstring' from 'matplotlib'
  (/home/alobo/.local/lib/python3.10/site-packages/matplotlib/ __init__
  .py) [#836](https://github.com/EnMAP-Box/enmap-box/issues/836)
* Missing Python Package (s) message is displayed at every
  start [#837](https://github.com/EnMAP-Box/enmap-box/issues/837)
* Enpt is missing and cannot be installed [#839](https://github.com/EnMAP-Box/enmap-box/issues/839)
* [EnmapBoxSettings] boolean values are not correctly handled [#851](https://github.com/EnMAP-Box/enmap-box/issues/851)
* Problem importing EnMAP data into QGIS 3.36 [#862](https://github.com/EnMAP-Box/enmap-box/issues/862)
* AttributeError: 'NoneType' object has no attribute '
  highlightedVariables' [#863](https://github.com/EnMAP-Box/enmap-box/issues/863)
* [RasterReader] open a WMS layer with "openWithGdal=False" isn't
  working [#865](https://github.com/EnMAP-Box/enmap-box/issues/865)
* EnMAP L2A data isn't scaled correctly between 0 and 1 [#879](https://github.com/EnMAP-Box/enmap-box/issues/879)
* [Scale/truncate/convert raster layer] algo is placed in the wrong algo
  group [#885](https://github.com/EnMAP-Box/enmap-box/issues/885)
* Couldn't load plugin 'enmapboxplugin' due to an error when calling its classFactory ()
  method  [#886](https://github.com/EnMAP-Box/enmap-box/issues/886)
* [SpectralView] GeoJSON library with NaN values not correctly
  plotted [#887](https://github.com/EnMAP-Box/enmap-box/issues/887)
* [PyPi Package Info] Latest version not displayed [#890](https://github.com/EnMAP-Box/enmap-box/issues/890)
* [Classification layer accuracy and area report] issue with unclassified pixel inside
  map [#900](https://github.com/EnMAP-Box/enmap-box/issues/900)
* [Data Sources] right-click on nodes inside a model file (*.pkl) gives
  error [#908](https://github.com/EnMAP-Box/enmap-box/issues/908)
* Spectral library axis flipped [#916](https://github.com/EnMAP-Box/enmap-box/issues/916)
* [SpectralLibraryUtils] SpectralLibraryUtils.writeToSource is creating wrong
  CRS [#936](https://github.com/EnMAP-Box/enmap-box/issues/936)

</details>

## Version 3.13 (2023-10-06)

_This release was tested under QGIS 3.28 (LTR), 3.32 and 3.34 (latest release)._

### New Features

#### Applications

* [Profile Analytics] auto-select a layer if none is selected
  yet [#122](https://github.com/EnMAP-Box/enmap-box/issues/122)
* [GEE TSE] shortcut for opening the custom collections folder [#395](https://github.com/EnMAP-Box/enmap-box/issues/395)
* [Raster Band Stacking] add option for preventing duplicated output band
  names [#468](https://github.com/EnMAP-Box/enmap-box/issues/468)
* [Profile Analytics] link profiles into SpectralView as current
  profiles [#530](https://github.com/EnMAP-Box/enmap-box/issues/530)
* [Profile Analytics] add option for linking profiles from GEE Time Series
  Explorer [#531](https://github.com/EnMAP-Box/enmap-box/issues/531)

#### Continuous Integration

* Add global option RAISE_ALL_EXCEPTIONS [#598](https://github.com/EnMAP-Box/enmap-box/issues/598)
* [Mambaforge/Conda installation] add YML file for QGIS Long Term Release (LTR)
  environment [#605](https://github.com/EnMAP-Box/enmap-box/issues/605)

#### Data / Metadata Model

* [Spectral resampling algos] introduce format for predefined
  sensors [#579](https://github.com/EnMAP-Box/enmap-box/issues/579)

#### GUI

* [Project Settings] add Project Open/Save buttons to EnMAP-Box main
  menu [#307](https://github.com/EnMAP-Box/enmap-box/issues/307)
* [Data Views panel] add context-menu shortcut for setting the layer name as map view
  name [#387](https://github.com/EnMAP-Box/enmap-box/issues/387)
* [Spectral View] better support for GeoJSON format [#423](https://github.com/EnMAP-Box/enmap-box/issues/423)
* [Project Settings] add Open Project button in Project menu [#446](https://github.com/EnMAP-Box/enmap-box/issues/446)
* FR: EnMAP-BoxContextMenuProvider [#513](https://github.com/EnMAP-Box/enmap-box/issues/513)
* [SpectralView] add distance xUnits [#525](https://github.com/EnMAP-Box/enmap-box/issues/525)
* [Data Views panel] add "Make Permanent..." option to layer context
  menu [#660](https://github.com/EnMAP-Box/enmap-box/issues/660)

#### Processing Algorithms

* Make feature name matching optional and not the default in ML
  predictions [#297](https://github.com/EnMAP-Box/enmap-box/issues/297)
* Use direct assignment between band number and detector in EnMAP L2A product specified in the
  METADATA.XML [#415](https://github.com/EnMAP-Box/enmap-box/issues/415)
* [Spectral Index Creator] add support for formulas with input bands given by center
  wavelength [#456](https://github.com/EnMAP-Box/enmap-box/issues/456)
* [Import EnMAP L2A product] add "Exclude bad bands" option [#461](https://github.com/EnMAP-Box/enmap-box/issues/461)
* [Classification workflow algo] the default feature matching by name is causing problems in case of duplicated
  names [#467](https://github.com/EnMAP-Box/enmap-box/issues/467)
* Implement algorithms for calculating spectral similarity between
  classes [#469](https://github.com/EnMAP-Box/enmap-box/issues/469)
* [Class fraction layer from categorized vector layer] add option to exclude border
  pixel [#478](https://github.com/EnMAP-Box/enmap-box/issues/478)
* [Raster math] add option for recoding input no data values [#479](https://github.com/EnMAP-Box/enmap-box/issues/479)
* Short of spectral separability tests [#494](https://github.com/EnMAP-Box/enmap-box/issues/494)
* [Spectral resampling (to EnMAP)] update EnMAP sensor model [#496](https://github.com/EnMAP-Box/enmap-box/issues/496)
* [Import EnMAP L2A product] support band order by detector [#515](https://github.com/EnMAP-Box/enmap-box/issues/515)
* [Raster math] don't create empty band names by default [#532](https://github.com/EnMAP-Box/enmap-box/issues/532)
* [Edit raster source band properties] allow expressions using counter variables to derive value
  lists [#539](https://github.com/EnMAP-Box/enmap-box/issues/539)
* [Processing algorithms] add option for manual includes into auto-generated processing algo RST
  files [#553](https://github.com/EnMAP-Box/enmap-box/issues/553)
* [Create classification/regression/unsupervised dataset algos] add "Exclude bad bands/features"
  option [#560](https://github.com/EnMAP-Box/enmap-box/issues/560)
* [Spectral resampling (to spectral raster layer wavelength and FWHM)] allow to select non-raster files specifying
  center wavelength and fwhm [#574](https://github.com/EnMAP-Box/enmap-box/issues/574)
* [Spectral resampling algos] add option for linear
  interpolation [#580](https://github.com/EnMAP-Box/enmap-box/issues/580)
* Implement random point-vector creation from raster layer
  value-ranges [#593](https://github.com/EnMAP-Box/enmap-box/issues/593)
* Implement an algorithm that creates a classification layer from a rendered
  image [#611](https://github.com/EnMAP-Box/enmap-box/issues/611)
* [Spectral resampling] use a file output widget for writing the
  SRF [#620](https://github.com/EnMAP-Box/enmap-box/issues/620)
* [Convolution filter algos] mark output no data bands as bad
  bands [#637](https://github.com/EnMAP-Box/enmap-box/issues/637)
* [Subset raster layer bands] add "Derive and exclude additional bad bands"
  option [#638](https://github.com/EnMAP-Box/enmap-box/issues/638)
* [Spectral Index Optimizer] filter non-finite values before
  fitting [#718](https://github.com/EnMAP-Box/enmap-box/issues/718)

#### Miscellaneous

* [Spectral View] use @symbol_color by default for a new profile
  visualization [#312](https://github.com/EnMAP-Box/enmap-box/issues/312)
* Make example datasets (berlin, potsdam) available via Menu > Tools > Developers > Example
  Datasets [#561](https://github.com/EnMAP-Box/enmap-box/issues/561)
* [Example Dataset] make the full EnMAP scene available for
  download [#566](https://github.com/EnMAP-Box/enmap-box/issues/566)
* [Example Dataset Potsdam] add library and
  continuous-vector-layer [#576](https://github.com/EnMAP-Box/enmap-box/issues/576)
* [Scripts] implement script for cutting EnMAP L2A scenes according to a given tiling
  scheme [#583](https://github.com/EnMAP-Box/enmap-box/issues/583)

### Fixed Bugs

<details><summary>Show all (61)</summary>

* [Profile Analytics] ignore or handle WMS layers properly [#443](https://github.com/EnMAP-Box/enmap-box/issues/443)
* [Scripts/create_plugin.py] can't build plugin (somehow related to
  Markdown) [#452](https://github.com/EnMAP-Box/enmap-box/issues/452)
* New error when starting EnMap-Box [#459](https://github.com/EnMAP-Box/enmap-box/issues/459)
* ValueError: ndarray is not C-contiguous [#463](https://github.com/EnMAP-Box/enmap-box/issues/463)
* Ubuntu 22.04: No module named 'PyQt5.pyrcc_main' [#466](https://github.com/EnMAP-Box/enmap-box/issues/466)
* [Classification workflow] temp files are written into the QGIS installation
  folder [#477](https://github.com/EnMAP-Box/enmap-box/issues/477)
* ValueError: Input contains NaN, infinity or a value too large for dtype ('
  float32'). [#495](https://github.com/EnMAP-Box/enmap-box/issues/495)
* [Translate raster layer] data gain/offset is getting lost, when translation an EnMAP L2A VRT to GTiff
  format [#501](https://github.com/EnMAP-Box/enmap-box/issues/501)
* Regression-based unmixing does not allow to select Endmember
  dataset [#503](https://github.com/EnMAP-Box/enmap-box/issues/503)
* "Predict classification layer" can not use RFc model [#504](https://github.com/EnMAP-Box/enmap-box/issues/504)
* Bug in beta leaf angle distribution within IVVRM (EnMAP-box
  3.12.1) [#507](https://github.com/EnMAP-Box/enmap-box/issues/507)
* FAILED tests/enmap-box/enmapboxprocessing/test_utils.py::TestUtils::
  test_gdalDataTypeToNumpyDataType [#508](https://github.com/EnMAP-Box/enmap-box/issues/508)
* [Data Views panel] opening the layer properties from the context menu not
  working [#541](https://github.com/EnMAP-Box/enmap-box/issues/541)
* Convolution Algorithm tests [#542](https://github.com/EnMAP-Box/enmap-box/issues/542)
* Plugin EnmapBox crashed QGIS [#546](https://github.com/EnMAP-Box/enmap-box/issues/546)
* Warning on startup: "Agricultural Applications already
  loaded" [#568](https://github.com/EnMAP-Box/enmap-box/issues/568)
* [Data Sources] Right-click list index out of range [#569](https://github.com/EnMAP-Box/enmap-box/issues/569)
* Can not open Map View [#570](https://github.com/EnMAP-Box/enmap-box/issues/570)
* [Map View] context menu content is shown twice [#572](https://github.com/EnMAP-Box/enmap-box/issues/572)
* [Spectral View] profiles not correctly displayed [#581](https://github.com/EnMAP-Box/enmap-box/issues/581)
* TypeError when running PRISMA L2D import in batch [#584](https://github.com/EnMAP-Box/enmap-box/issues/584)
* [Processing] clicking the "Run as Batch Process" button when running in PyCharm not
  working [#585](https://github.com/EnMAP-Box/enmap-box/issues/585)
* [Spectral convolution Ricker Wavelet filter] ValueError: Setting nan_treatment='interpolate' requires the kernel to be
  normalized [#587](https://github.com/EnMAP-Box/enmap-box/issues/587)
* ModuleNotFoundError: No module named 'enmapboxexampledata' [#588](https://github.com/EnMAP-Box/enmap-box/issues/588)
* [Raster math] broken link [#591](https://github.com/EnMAP-Box/enmap-box/issues/591)
* Import L2A EnMAP data - error [#595](https://github.com/EnMAP-Box/enmap-box/issues/595)
* Raster Math IndexError: list index out of range [#601](https://github.com/EnMAP-Box/enmap-box/issues/601)
* AttributeError:module 'numpy' has no attribute 'float'. [#604](https://github.com/EnMAP-Box/enmap-box/issues/604)
* ValueError: node array from the pickle has an incompatible
  dtype [#614](https://github.com/EnMAP-Box/enmap-box/issues/614)
* [Raster math] make the default output optional [#615](https://github.com/EnMAP-Box/enmap-box/issues/615)
* [QPS readENVIHeader] reading header file fails if binary file isn't
  available [#622](https://github.com/EnMAP-Box/enmap-box/issues/622)
* Classificationfromrenderedimagealgorithm.py: TypeError (Python
  3.10) [#626](https://github.com/EnMAP-Box/enmap-box/issues/626)
* [Location Browser] gives requests.exceptions.JSONDecodeError [#636](https://github.com/EnMAP-Box/enmap-box/issues/636)
* [Location Browser] Geocoding search not working [#639](https://github.com/EnMAP-Box/enmap-box/issues/639)
* [Import Spectral Profiles dialog] Raster Layer imports are not correctly scaled und no-data values aren't correctly
  set to NaN [#641](https://github.com/EnMAP-Box/enmap-box/issues/641)
* [Spectral View] raster wavelength not recognized [#642](https://github.com/EnMAP-Box/enmap-box/issues/642)
* [Spectral Processing] progress bar indicates processing after algorithm
  finishes [#643](https://github.com/EnMAP-Box/enmap-box/issues/643)
* [Spectral Processing] after clicking on "Run" the dialog should be switching to the "Log"
  tab [#644](https://github.com/EnMAP-Box/enmap-box/issues/644)
* [Spectral Processing] Python crashes when selecting "Translate raster
  layer" [#645](https://github.com/EnMAP-Box/enmap-box/issues/645)
* [Spectral Processing] algo parameters not shown  [#647](https://github.com/EnMAP-Box/enmap-box/issues/647)
* [Profile Analystics] Open within QGIS causes TypeError [#649](https://github.com/EnMAP-Box/enmap-box/issues/649)
* ERROR [#654](https://github.com/EnMAP-Box/enmap-box/issues/654)
* [Processing algorithm dialog] outdated link for the Help
  button [#659](https://github.com/EnMAP-Box/enmap-box/issues/659)
* [PIP Package Installer] is broken [#671](https://github.com/EnMAP-Box/enmap-box/issues/671)
* Documentation on Installation [#672](https://github.com/EnMAP-Box/enmap-box/issues/672)
* [Classification workflow] not working with testdataset [#688](https://github.com/EnMAP-Box/enmap-box/issues/688)
* EnMap installation - trouble with Python library [#690](https://github.com/EnMAP-Box/enmap-box/issues/690)
* Error loading 'Classification Workflow (Advanced) [#694](https://github.com/EnMAP-Box/enmap-box/issues/694)
* EnmapBox cannot be installed through Flatpak [#707](https://github.com/EnMAP-Box/enmap-box/issues/707)
* AttributeError: type object 'QgsMapLayerProxyModel' has no attribute '
  Filters'  [#713](https://github.com/EnMAP-Box/enmap-box/issues/713)
* [Spectral View] collected pixel profiles aren't showing up inside a map
  view [#720](https://github.com/EnMAP-Box/enmap-box/issues/720)
* [Class separability report algo] output is printed into the QGIS Python Console instead of the algo
  log [#722](https://github.com/EnMAP-Box/enmap-box/issues/722)
* Link for requirements in docs not valid [#725](https://github.com/EnMAP-Box/enmap-box/issues/725)
* [Regression layer accuracy report] scatter plot figures not shown in
  report [#727](https://github.com/EnMAP-Box/enmap-box/issues/727)
* [Spectral View] GeoJSON library not correctly visualized [#731](https://github.com/EnMAP-Box/enmap-box/issues/731)
* [Map View] Setting QGIS Map center/extent does not work [#738](https://github.com/EnMAP-Box/enmap-box/issues/738)
* [Scatter Plot] funny behaviour on move houver event for empty
  plots [#745](https://github.com/EnMAP-Box/enmap-box/issues/745)
* [PIP Installer] subprocess.CalledProcessError: Command '...\Python39\python3.exe -m pip list' returned non-zero exit
  status 1. [#760](https://github.com/EnMAP-Box/enmap-box/issues/760)
* [Save raster layer as] Output options aren't applied [#808](https://github.com/EnMAP-Box/enmap-box/issues/808)
* Decorrelation stretch rendering does not work [#811](https://github.com/EnMAP-Box/enmap-box/issues/811)
* [Spectral View] import profiles from raster isn't working [#819](https://github.com/EnMAP-Box/enmap-box/issues/819)

</details>

## Version 3.12 (2023-04-04)

_This release was tested under QGIS 3.28 (LTR)._

### New Features

#### Applications

* Implement a Raster Band Stacking (EO4Q) app [#155](https://github.com/EnMAP-Box/enmap-box/issues/155)
* Implement a Location Browser [EO4Q] app [#200](https://github.com/EnMAP-Box/enmap-box/issues/200)
* Implement Sensor Product Import (EO4Q) app [#211](https://github.com/EnMAP-Box/enmap-box/issues/211)
* [Location Browser] support WKT geometries [#218](https://github.com/EnMAP-Box/enmap-box/issues/218)
* [Profile Analytics] add code editor widget [#229](https://github.com/EnMAP-Box/enmap-box/issues/229)
* Connect to the QGIS Temporal Controller panel and add support for temporal raster
  stacks [#245](https://github.com/EnMAP-Box/enmap-box/issues/245)
* [Raster Layer Styling] add a range-slider for interactively masking values to be
  displayed [#247](https://github.com/EnMAP-Box/enmap-box/issues/247)
* [Temporal Raster Stack Controller] add support for
  QgsPalettedRasterRenderer [#255](https://github.com/EnMAP-Box/enmap-box/issues/255)
* [RasterReader API class] implement method that returns pixel-wise cover fractions of a
  polygon-geometry [#263](https://github.com/EnMAP-Box/enmap-box/issues/263)
* [Profile Analytics] implement temporal timeseries fitting UFUNC using RBF Ensemble
  approach [#273](https://github.com/EnMAP-Box/enmap-box/issues/273)
* [GEE TSE app] properly handle missing STAC files for custom
  collections [#369](https://github.com/EnMAP-Box/enmap-box/issues/369)
* [Spectral Index Creator] use full name as band name [#390](https://github.com/EnMAP-Box/enmap-box/issues/390)

#### Continuous Integration

* Enmapboxtestdata.SensorProducts problems [#318](https://github.com/EnMAP-Box/enmap-box/issues/318)

#### Data / Metadata Model

* Support NETCDF_DIM_time format as date time metadata [#251](https://github.com/EnMAP-Box/enmap-box/issues/251)

#### GUI

* Allow to open/import external sensor products like Landsat via drag&drop of the products
  folder [#124](https://github.com/EnMAP-Box/enmap-box/issues/124)
* [Spectral Library View] use speclib default style  [#197](https://github.com/EnMAP-Box/enmap-box/issues/197)
* Allow to store project settings [#201](https://github.com/EnMAP-Box/enmap-box/issues/201)

#### Processing Algorithms

* [Import EnMAP L2A product algorithm] add options for handling the detector
  overlap [#216](https://github.com/EnMAP-Box/enmap-box/issues/216)
* [Raster math] improve temp-variable handling [#235](https://github.com/EnMAP-Box/enmap-box/issues/235)
* [Regression-based unmixing] add option for sum of unmixing to 1
  constraint [#239](https://github.com/EnMAP-Box/enmap-box/issues/239)
* Implement a simple and interactive 3D spectral data cube
  visualization [#272](https://github.com/EnMAP-Box/enmap-box/issues/272)
* Implement EMIT L2A sensor product import algorithm [#278](https://github.com/EnMAP-Box/enmap-box/issues/278)
* [Create spectral indices algorithm] result VRT shouldn't be dependent on _temp
  folder [#292](https://github.com/EnMAP-Box/enmap-box/issues/292)

#### Miscellaneous

* Implement a MultipleRasterBandSelectionWidget [#180](https://github.com/EnMAP-Box/enmap-box/issues/180)
* Implement a Resource Gallery dev-tool [#193](https://github.com/EnMAP-Box/enmap-box/issues/193)
* Implement a custom BuildVrtStack function [#217](https://github.com/EnMAP-Box/enmap-box/issues/217)
* Reporting [#258](https://github.com/EnMAP-Box/enmap-box/issues/258)
* Make typeguard optional [#345](https://github.com/EnMAP-Box/enmap-box/issues/345)

### Fixed Bugs

<details><summary>Show all (70)</summary>

* The setup for testing non-blocking-dependencies is gone. [#176](https://github.com/EnMAP-Box/enmap-box/issues/176)
* CatBootRegressor issue [#189](https://github.com/EnMAP-Box/enmap-box/issues/189)
* [Regression Workflow] TypeError: type of argument "meanAbsoluteError" must be either float or
  int [#190](https://github.com/EnMAP-Box/enmap-box/issues/190)
* [Create classification dataset (from categorized vector layer with attribute table) algo] can't select vector table as
  input [#198](https://github.com/EnMAP-Box/enmap-box/issues/198)
* [Raster Band Stacking] Toggle Selection is not working
  correctly [#208](https://github.com/EnMAP-Box/enmap-box/issues/208)
* [GEE TSE] data is not scaled before index calculation [#210](https://github.com/EnMAP-Box/enmap-box/issues/210)
* [Raster Layer Styling] error when changing from multiband to singleband
  raster [#213](https://github.com/EnMAP-Box/enmap-box/issues/213)
* [Sensor Product Import] cancelling the import algo will still open the metadata
  file [#214](https://github.com/EnMAP-Box/enmap-box/issues/214)
* [Flatpak] Box won't start - KeyError: '__file__' [#215](https://github.com/EnMAP-Box/enmap-box/issues/215)
* Glossary links are missing in algorithm descriptions [#233](https://github.com/EnMAP-Box/enmap-box/issues/233)
* [Raster math] using vector fields not working [#236](https://github.com/EnMAP-Box/enmap-box/issues/236)
* [GEE TSE] data stretch is not working in Composite Mode [#244](https://github.com/EnMAP-Box/enmap-box/issues/244)
* [Profile Analytics] problem with layers that have no CRS set [#252](https://github.com/EnMAP-Box/enmap-box/issues/252)
* [Temporal Raster Stack Controller] the toolbar button is toggeling all layers and not only the selected
  once [#254](https://github.com/EnMAP-Box/enmap-box/issues/254)
* [Sensor Product Import] panel is not showing up in QGIS when clicking the toolbar
  button [#259](https://github.com/EnMAP-Box/enmap-box/issues/259)
* Improve EnMAP L2B product export to ENVI BSQ format [#267](https://github.com/EnMAP-Box/enmap-box/issues/267)
* [S2 Product Import] Dataset Metadata is dropped in the
  stacking [#269](https://github.com/EnMAP-Box/enmap-box/issues/269)
* [Spectral profile sources] Python error when selecting raster
  source [#275](https://github.com/EnMAP-Box/enmap-box/issues/275)
* [Data Sources] Opening vector sources with multiple layers (e.g.
  GPKG) [#286](https://github.com/EnMAP-Box/enmap-box/issues/286)
* ModuleNotFoundError: No module named 'enmapbox.settings' [#287](https://github.com/EnMAP-Box/enmap-box/issues/287)
* [Sensor Product Import] wrong PRISMA algorithm is triggered [#289](https://github.com/EnMAP-Box/enmap-box/issues/289)
* Spectral Convolution Savitsky-Golay Filter issue [#306](https://github.com/EnMAP-Box/enmap-box/issues/306)
* [Save raster layer as] error when saving to temp-file [#310](https://github.com/EnMAP-Box/enmap-box/issues/310)
* [Spectral View] when opening a library, the attribute table is shown, but the corresponding button isn't
  checked [#311](https://github.com/EnMAP-Box/enmap-box/issues/311)
* [Spectral View] Save Edits is messing up attribute table
  values [#315](https://github.com/EnMAP-Box/enmap-box/issues/315)
* Mac users: application "Soil applications -->Ensomap" not
  available [#327](https://github.com/EnMAP-Box/enmap-box/issues/327)
* TypeError: Subscripted generics cannot be used with class and instance
  checks [#330](https://github.com/EnMAP-Box/enmap-box/issues/330)
* [Location Browser] error in case of no map view available [#335](https://github.com/EnMAP-Box/enmap-box/issues/335)
* [GEE Time Series Explorer] panel is not showing up [#337](https://github.com/EnMAP-Box/enmap-box/issues/337)
* [Sensor data import] EnMAP L1C data import fails  [#338](https://github.com/EnMAP-Box/enmap-box/issues/338)
* [GEE Time Series Explorer] Collections don't load [#339](https://github.com/EnMAP-Box/enmap-box/issues/339)
* [Create regression dataset (from continuous-valued vector layer and feature raster)] extent mismatch
  error [#341](https://github.com/EnMAP-Box/enmap-box/issues/341)
* Missing packages after upgrading 3.11.1 to 3.12alpha7. [#351](https://github.com/EnMAP-Box/enmap-box/issues/351)
* ModuleNotFoundError: No module named 'pkg_resources'  [#357](https://github.com/EnMAP-Box/enmap-box/issues/357)
* RasterReader fails to read wavelength and wavelength units from
  QML [#358](https://github.com/EnMAP-Box/enmap-box/issues/358)
* [GEE TSE app] fix typo in collection [#364](https://github.com/EnMAP-Box/enmap-box/issues/364)
* AttributeError: type object 'SensorProducts' has no attribute '
  Enmap' [#365](https://github.com/EnMAP-Box/enmap-box/issues/365)
* Several unit test errors [#366](https://github.com/EnMAP-Box/enmap-box/issues/366)
* Moving Spectral Library view causes AttributeError: 'NoneType' object has no attribute '
  moveDock'  [#375](https://github.com/EnMAP-Box/enmap-box/issues/375)
* Syntax error within "Spectral Profiles Sources" window [#376](https://github.com/EnMAP-Box/enmap-box/issues/376)
* AttributeError: 'NoneType' object has no attribute '
  dataSources' [#377](https://github.com/EnMAP-Box/enmap-box/issues/377)
* AttributeError: 'NoneType' object has no attribute '
  floatDock' [#379](https://github.com/EnMAP-Box/enmap-box/issues/379)
* [Location Browser app] cleanup old boundary layer from the data sources
  panel [#388](https://github.com/EnMAP-Box/enmap-box/issues/388)
* [Import Sentinel-2 L2A product] data is not scaled between 0 and
  1 [#391](https://github.com/EnMAP-Box/enmap-box/issues/391)
* Problems with Spectral Viewer [#392](https://github.com/EnMAP-Box/enmap-box/issues/392)
* Wrong GitHub clone URL [#393](https://github.com/EnMAP-Box/enmap-box/issues/393)
* [Spectral View] raster layer renderer bar not shown for SingleBandPseudocolor
  renderer [#394](https://github.com/EnMAP-Box/enmap-box/issues/394)
* [Data Sources] error when opening a vector layer in QGIS
  3.30.0 [#396](https://github.com/EnMAP-Box/enmap-box/issues/396)
* [Convex hull and continuum-removal] incorrect output for EnMAP L2A
  products [#397](https://github.com/EnMAP-Box/enmap-box/issues/397)
* QGIS crashes when activating the EnMAP-Box plugin [#403](https://github.com/EnMAP-Box/enmap-box/issues/403)
* "TypeError: 'NoneType' object is not subscriptable" when opening a saved project in
  QGIS [#414](https://github.com/EnMAP-Box/enmap-box/issues/414)
* [QPS] SpectralLibrary class is deprecated, replace usages with
  SpectralLibraryUtils [#417](https://github.com/EnMAP-Box/enmap-box/issues/417)
* [qps] Can not read HDF4 error while Box is not opened/used [#418](https://github.com/EnMAP-Box/enmap-box/issues/418)
* [Spectral View] content of GeoJSON file not correctly
  recognized [#422](https://github.com/EnMAP-Box/enmap-box/issues/422)
* [SpecMixApp] is broken [#426](https://github.com/EnMAP-Box/enmap-box/issues/426)
* Several icons aren't available anymore [#429](https://github.com/EnMAP-Box/enmap-box/issues/429)
* ValueError: unsupported data type: int64 [#433](https://github.com/EnMAP-Box/enmap-box/issues/433)
* SpectralLibrary class was removed and replaced by QgsVectorLayer, which causes unittests to
  fail [#434](https://github.com/EnMAP-Box/enmap-box/issues/434)
* PytestCollectionWarning: cannot collect test class 'TestCase' because it has a __init__
  constructor [#438](https://github.com/EnMAP-Box/enmap-box/issues/438)
* OSError: [Errno 6] No such device or address, SensorProducts [#439](https://github.com/EnMAP-Box/enmap-box/issues/439)
* TestClassFractionRenderer: sklearn.utils._
  param_validation.InvalidParameterError  [#440](https://github.com/EnMAP-Box/enmap-box/issues/440)
* TypeError: type of argument "value" must be one of (int, str); got numpy.int64
  instead [#448](https://github.com/EnMAP-Box/enmap-box/issues/448)
* Couldn't load plugin 'enmapboxplugin' due to an error when calling its classFactory ()
  method  [#453](https://github.com/EnMAP-Box/enmap-box/issues/453)
* Import Spectral Profiles -> from Raster Layer dialog [#454](https://github.com/EnMAP-Box/enmap-box/issues/454)
* Incorrect geocoding of PRISMA L2D data imported via Import
  dialog [#473](https://github.com/EnMAP-Box/enmap-box/issues/473)
* Pixel Profile: Spectral Library Viewer does not open  [#488](https://github.com/EnMAP-Box/enmap-box/issues/488)
* [Spectral resampling (to Landsat 4/5 TM)] resampling an EnMAP L2A to Landsat isn't working
  correctly [#490](https://github.com/EnMAP-Box/enmap-box/issues/490)
* IndexError when trying to import PRISMA L2D data [#497](https://github.com/EnMAP-Box/enmap-box/issues/497)
* AttributeError: module 'numpy' has no attribute 'float' [#510](https://github.com/EnMAP-Box/enmap-box/issues/510)
* TypeError: QgsMapToolAddFeature. __init__() got multiple values for argument '
  mode' [#516](https://github.com/EnMAP-Box/enmap-box/issues/516)

</details>

## Version 3.11 (2022-10-09)

_This release was tested under QGIS 3.26._

### New Features

#### Applications

* Interactive setting of bad bands in the Raster Layer
  Styling/Gray [#31](https://github.com/EnMAP-Box/enmap-box/issues/31)
* Support spatial profile plotting [#58](https://github.com/EnMAP-Box/enmap-box/issues/58)
* Add dual-band pseudocolor renderer [#70](https://github.com/EnMAP-Box/enmap-box/issues/70)
* Implement 3-band HSV color model renderer [#73](https://github.com/EnMAP-Box/enmap-box/issues/73)
* Implement 4-band CMYK color model renderer [#74](https://github.com/EnMAP-Box/enmap-box/issues/74)
* [Bivariate Color Raster Renderer app] make upper-right color
  optional [#77](https://github.com/EnMAP-Box/enmap-box/issues/77)
* [Bivariate Color Raster Renderer app] add user defined min/max
  settings [#79](https://github.com/EnMAP-Box/enmap-box/issues/79)
* Implement a Profile Analytics app [#81](https://github.com/EnMAP-Box/enmap-box/issues/81)
* Implement RGB renderer with bands from multiple raster
  sources [#112](https://github.com/EnMAP-Box/enmap-box/issues/112)

#### Continuous Integration

* Setup GH Action to check code styling  [#13](https://github.com/EnMAP-Box/enmap-box/issues/13)
* Setup GH Actions to check unittests [#14](https://github.com/EnMAP-Box/enmap-box/issues/14)

#### Data / Metadata Model

* Allow human-readable JSON version of the PKL dataset [#21](https://github.com/EnMAP-Box/enmap-box/issues/21)
* Support old FORCE v1.2 TSI format [#111](https://github.com/EnMAP-Box/enmap-box/issues/111)

#### Processing Algorithms

* Reimplement Reclassify app and algorithm [#15](https://github.com/EnMAP-Box/enmap-box/issues/15)
* [Spectral Index Optimizer algorithm] make it a core algo and
  overhaul [#19](https://github.com/EnMAP-Box/enmap-box/issues/19)

#### Miscellaneous

* Application path not initialized [#4](https://github.com/EnMAP-Box/enmap-box/issues/4)
* RasterReader wavelength fails with FORCE TSI images [#9](https://github.com/EnMAP-Box/enmap-box/issues/9)

### Fixed Bugs

<details><summary>Show all (49)</summary>

* Link extraction from glossary.rst is broken [#1](https://github.com/EnMAP-Box/enmap-box/issues/1)
* Temporal pixel profile from FORCE TSI raster not correctly displayed in
  SpectralView [#5](https://github.com/EnMAP-Box/enmap-box/issues/5)
* Several exampledata files are missing [#7](https://github.com/EnMAP-Box/enmap-box/issues/7)
* Fix DeprecationWarning: QgsMapLayer.saveDefaultStyle () is deprecated message, success = layer.saveDefaultStyle
  () [#8](https://github.com/EnMAP-Box/enmap-box/issues/8)
* 'there is no matching overloaded signal' error on identify cursor location
  value [#12](https://github.com/EnMAP-Box/enmap-box/issues/12)
* SVR errors [#18](https://github.com/EnMAP-Box/enmap-box/issues/18)
* Color Space Explorer becomes unresponsive after using Decorrelation Stretch
  Renderer [#27](https://github.com/EnMAP-Box/enmap-box/issues/27)
* Read and apply hdr field "default bands" if present for initial color composite
  display [#28](https://github.com/EnMAP-Box/enmap-box/issues/28)
* Impossible to add created vector to a new/existing map via data source context
  menu [#32](https://github.com/EnMAP-Box/enmap-box/issues/32)
* Attribute form doesn't appears on EnMAP-Box map [#33](https://github.com/EnMAP-Box/enmap-box/issues/33)
* [Data source tree] GEE Data Catalog Plugin color composition doesn't
  work [#34](https://github.com/EnMAP-Box/enmap-box/issues/34)
* Sample raster layer values error : "TypeError: type of argument "coverageMin" must be int; got float
  instead" [#35](https://github.com/EnMAP-Box/enmap-box/issues/35)
* Dropping a Sentinel-2 product into the MapView area isn't triggering the correct import
  algorithm [#42](https://github.com/EnMAP-Box/enmap-box/issues/42)
* Replace or remove user specific / local file paths [#45](https://github.com/EnMAP-Box/enmap-box/issues/45)
* RasterReader: undefined name Qgis [#46](https://github.com/EnMAP-Box/enmap-box/issues/46)
* Error mouse move? [#50](https://github.com/EnMAP-Box/enmap-box/issues/50)
* Drag&drop EnMAP-Box source to QGIS will open the source twice [#60](https://github.com/EnMAP-Box/enmap-box/issues/60)
* [GEE TSE app] change from S2_SR collection to S2_SR_HARMONIZED [#64](https://github.com/EnMAP-Box/enmap-box/issues/64)
* Bad behaviour when dropping a raster layer on a map view that has no default
  style  [#80](https://github.com/EnMAP-Box/enmap-box/issues/80)
* [Spectral Profile Sources panel] using Source = "Last raster layer" not
  working [#83](https://github.com/EnMAP-Box/enmap-box/issues/83)
* SpectralProfile widget type is shown twice [#86](https://github.com/EnMAP-Box/enmap-box/issues/86)
* Process `ApplyMaskLayerToRasterLayer` fails with an
  `AttributeError` [#87](https://github.com/EnMAP-Box/enmap-box/issues/87)
* SpatialPoint.toPixelPosition is broken [#88](https://github.com/EnMAP-Box/enmap-box/issues/88)
* Raster Math error [#92](https://github.com/EnMAP-Box/enmap-box/issues/92)
* [Apply mask layer to raster layer] cannot convert float NaN to
  integer [#95](https://github.com/EnMAP-Box/enmap-box/issues/95)
* [Raster layer styling panel] Remove style for defaut wms [#96](https://github.com/EnMAP-Box/enmap-box/issues/96)
* Incorrect symbol in plot style widget [#97](https://github.com/EnMAP-Box/enmap-box/issues/97)
* Dropping PRISMA product into EnMAP-Box is broken [#100](https://github.com/EnMAP-Box/enmap-box/issues/100)
* [EnGeoMAP] GUI does not start [#101](https://github.com/EnMAP-Box/enmap-box/issues/101)
* ModuleNotFoundError: No module named '
  geetimeseriesexplorerapp'  [#105](https://github.com/EnMAP-Box/enmap-box/issues/105)
* Blank red band when adding multiband raster layer in default colors
  (RGB) [#106](https://github.com/EnMAP-Box/enmap-box/issues/106)
* Missing test or example files [#110](https://github.com/EnMAP-Box/enmap-box/issues/110)
* [Processing] scipy ndimage filters "layers were not correctly
  generated" [#116](https://github.com/EnMAP-Box/enmap-box/issues/116)
* [Processing] Stack raster layers - 'RasterWriter' object has no attribute
  'removeMetadata' [#117](https://github.com/EnMAP-Box/enmap-box/issues/117)
* [Classification layer accuracy report] TypeError [#120](https://github.com/EnMAP-Box/enmap-box/issues/120)
* [Create RGB from Class Probabilitiy / Fraction Layer algo]
  RuntimeError [#133](https://github.com/EnMAP-Box/enmap-box/issues/133)
* Error in "Class fraction layer from categorized vector
  layer"  [#135](https://github.com/EnMAP-Box/enmap-box/issues/135)
* [About window] Licence "File not found" [#136](https://github.com/EnMAP-Box/enmap-box/issues/136)
* [Processing toolbox] Debugging algo in list [#139](https://github.com/EnMAP-Box/enmap-box/issues/139)
* [HSV Renderer] displayed image is all black [#140](https://github.com/EnMAP-Box/enmap-box/issues/140)
* QgsMapLayer menus are not created in case of ModuleNotFound exceptions in
  sub-applications [#143](https://github.com/EnMAP-Box/enmap-box/issues/143)
* [GDAL Metadata] editing metadata is broken (ENVI files only) [#147](https://github.com/EnMAP-Box/enmap-box/issues/147)
* Remove "float" button for already floating views [#157](https://github.com/EnMAP-Box/enmap-box/issues/157)
* [Save raster layer as algo] fix algo description [#168](https://github.com/EnMAP-Box/enmap-box/issues/168)
* Create classification dataset (from categorized vector layer and feature raster)
  error [#177](https://github.com/EnMAP-Box/enmap-box/issues/177)
* Location map tool is broken [#242](https://github.com/EnMAP-Box/enmap-box/issues/242)
* [Map View] 'QgsPointXY' object has no attribute 'toCrs' [#243](https://github.com/EnMAP-Box/enmap-box/issues/243)
* [GEE Time Series Explorer] fix problem with STAC format
  changes [#283](https://github.com/EnMAP-Box/enmap-box/issues/283)
* NetCDF4 requirement blocks main GUI [#401](https://github.com/EnMAP-Box/enmap-box/issues/401)

</details>

