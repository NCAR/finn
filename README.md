# FINN: Fire INventory from NCAR

The Fire Inventory from NCAR (FINN) model calculates open fire emissions of trace gases and aerosols based on satellite detections of thermal anomalies.

The description of FINNv2 was published in Wiedinmyer et al. (2023): https://gmd.copernicus.org/articles/16/3873/2023/

Emissions calculated with FINN are freely available from NSF NCAR.  For more information visit the ACOM/NCAR FINN webpage: https://www2.acom.ucar.edu/modeling/finn-fire-inventory-ncar and the FINN wiki: https://wiki.ucar.edu/spaces/FINN/pages/405569991/FINN+Home

The process for calculating emissions with FINNv2.5 is to first run the preprocessor, which combines nearby fire detections into fire regions from MODIS and VIIRS observations, and writes a file containing the location, area, vegetation type, etc., for each fire. Second, the IDL emissions code is run, which estimates the biomass burned for each fire, and applies emission factors for each fire based on vegetation type to calculate the base species (BC, OC, CO, NOx, NMVOC, etc.), and then the total NMVOC is speciated into individual VOCs for MOZART, SAPRC99 and GEOS-Chem chemical mechanisms.

Documentation for GIS Preprocessor is README_preprocessor.md

Documentation for Emission estimator is README_emissions.md

A fortran program for gridding the emissions text files is also provided in this directory.
