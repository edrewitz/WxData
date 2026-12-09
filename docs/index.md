---
layout: default
title: My Project Home
---
<img src="https://github.com/edrewitz/WxData/blob/main/icons/wxdata_logo.png.png?raw=true" width="400" height="400" alt="Alt text" />

***(C) Eric J. Drewitz 2025-2026***

[![Conda Recipe](https://img.shields.io/badge/recipe-wxdata-green.svg)](https://anaconda.org/conda-forge/wxdata) [![Conda Version](https://img.shields.io/conda/vn/conda-forge/wxdata.svg)](https://anaconda.org/conda-forge/wxdata) ![PyPI](https://img.shields.io/pypi/v/wxdata?label=pypi%20wxdata) 

[![Conda Platforms](https://img.shields.io/conda/pn/conda-forge/wxdata.svg)](https://anaconda.org/conda-forge/wxdata) 
[![Anaconda-Server Badge](https://anaconda.org/conda-forge/wxdata/badges/license.svg)](https://anaconda.org/conda-forge/wxdata) [![Anaconda-Server Badge](https://anaconda.org/conda-forge/wxdata/badges/latest_release_date.svg)](https://anaconda.org/conda-forge/wxdata) 

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17727621.svg)](https://doi.org/10.5281/zenodo.17727621)

**Anaconda Downloads**

[![Conda Downloads](https://img.shields.io/conda/dn/conda-forge/wxdata.svg)](https://anaconda.org/conda-forge/wxdata)


**PIP Downloads**

[![PyPI Downloads](https://static.pepy.tech/personalized-badge/wxdata?period=total&units=INTERNATIONAL_SYSTEM&left_color=BLACK&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/wxdata)


## Table of Contents

1) [About WxData](https://edrewitz.github.io/WxData/#about-wxdata)

2) [Installation Instructions](https://edrewitz.github.io/WxData/#installation-instructions)

3) [WxData Documentation](https://edrewitz.github.io/WxData/#wxdata-documentation)
   
   1. [Real-Time Data Clients](https://edrewitz.github.io/WxData/#real-time-data-clients)
      
   2. [Archived Data Clients](https://edrewitz.github.io/WxData/#archived-data-clients)
      
   3. [Command Line Interface & Shell Scripting](https://edrewitz.github.io/WxData/#command-line-interface--shell-scripting)
      
   4. [Raw Data Clients](https://edrewitz.github.io/WxData/#raw-data-clients)
      
   5. [Post-Processors](https://edrewitz.github.io/WxData/#post-processors)
       
   6. [Data Querying Tools](https://edrewitz.github.io/WxData/#data-querying-tools)
       
   7. [Data Transformation & Gap Filling Tools](https://edrewitz.github.io/WxData/#data-transformation--gap-filling-tools)
       
   8. [Automated Python Workflow Tools](https://edrewitz.github.io/WxData/#automated-python-workflow-tools)
       
   9. [Open-Meteo API](https://edrewitz.github.io/WxData/#open-meteo-api)

4) [WxData Tutorials](https://edrewitz.github.io/WxData/#wxdata-tutorials)

5) [Server List](https://edrewitz.github.io/WxData/#server-list)

6) [Citations](https://edrewitz.github.io/WxData/#citations)

7) [Data Sources](https://edrewitz.github.io/WxData/#data-sources)

## About WxData

WxData is a Python package that has many clients for retrieving and processing various types of meteorological datasets (both real-time and archived) with a focus on automation. 
These datasets include 20+ Weather Forecast Models, Observational Data, Radar Data, Fuels Data (Fire Weather), Observed Upper-Air Sounding Data, Real-Time Mesoscale Analysis, Gridded NOAA National Weather Service Forecasts and Gridded NOAA Storm Prediction Center Outlooks, NOAA Climate Prediction Center Outlooks, as well as interfaces with the Open-Meteo and AirNow APIs. 

- WxData has a command-line interface so users can write shell scripts to retrieve weather data.

- WxData has support for server choice and rotation (if a server fails to respond) between the following:

   -  NCEP/NOMADS -> Amazon Web Services -> Google Cloud

   - ECMWF Open-Data -> Amazon Web Services -> Google Cloud

- WxData makes it easy for users to create automated ETL pipelines for their weather operations.

   - These automated ETL pipelines can be quite advanced (i.e. multiple concurrent GRIB2 file downloads between the main [i.e. NCEP/NOMADS] and cloud servers [i.e. AWS & Google Cloud] to spread the traffic between multiple servers (and you can use a proxy server if you choose) -> extracting an `xarray.array` from the GRIB2 files -> cleaning the `xarray.array` and decoding the GRIB2 variable keys into plain-language -> transforming & exporting the cleaned and decoded `xarray.array` into a NETCDF (.nc) file.    

- WxData supports GRIB -> NETCDF transformations.

- WxData decodes GRIB2 variable keys into plain-language and returns an `xarray.array` with the decoded variable keys.

- WxData has safeguards that prevent hitting server rate-limits.

- WxData has a medley of tools to query, fill gaps and transform data.

- WxData has additional tools to assist users with Python automated workflows. 

- WxData allows users who work on VPNs and behind firewalls to access data through a user-specified proxy server.

[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

## Installation Instructions

**How To Install**

Copy and paste either command into your terminal or anaconda prompt:

*Install via Anaconda*

`conda install wxdata`

OR

`mamba install wxdata`

*Install via pip*

`pip install wxdata`

**How To Update To The Latest Version**

Copy and paste either command into your terminal or anaconda prompt:

*Update via Anaconda*

***This is for users who initially installed WxData through Anaconda***

`conda update wxdata`

OR

`mamba update wxdata`

*Update via pip*

***This is for users who initially installed WxData through pip***

`pip install --upgrade wxdata`

***Important Compatibility Information***

When a new version of Python comes out, it might not be compatible with the C++ eccodes library immediately (especially on pip/pypi versions).

This issue arises when the user is post-processing GRIB data.

There are two options to resolve this issue:

i) Install wxdata via Anaconda/Miniconda3 --> `conda install wxdata`

ii) Set up a new environment with an earlier version of Python (must be Python >= 3.10) and then `pip install wxdata`

[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

--------------------------------------------------------------------------------------------

## WxData Documentation

#### Real-Time Data Clients

***Global Forecast System (GFS)***
1. [GFS0P25](https://edrewitz.github.io/WxData/GFS0P25)
2. [GFS0P25 SECONDARY PARAMETERS](https://edrewitz.github.io/WxData/GFS0P25%20Secondary%20Parameters)
3. [GFS0P50](https://edrewitz.github.io/WxData/GFS0P50)

***AI Global Forecast System (AIGFS)***
1. [AIGFS](https://edrewitz.github.io/WxData/aigfs)

***Climate Forecast System (CFS)***
1. [CFS Pressure](https://edrewitz.github.io/WxData/cfs_pressure)
2. [CFS Flux](https://edrewitz.github.io/WxData/cfs_flux)

***Hybrid Global Ensemble Forecast System (HGEFS)***
1. [HGEFS](https://edrewitz.github.io/WxData/hgefs)

***Global Ensemble Forecast System (GEFS)***
1. [GEFS0P50](https://edrewitz.github.io/WxData/GEFS0P50)
2. [GEFS0P50 SECONDARY PARAMETERS](https://edrewitz.github.io/WxData/GEFS0P50%20Secondary%20Parameters)
3. [GEFS0P25](https://edrewitz.github.io/WxData/GEFS0P25)

***AI Global Ensemble Forecast System (AIGEFS)***
1. [AIGEFS Members (Pressure Parameters)](https://edrewitz.github.io/WxData/aigefs_pressure_members)
2. [AIGEFS Members (Surface Parameters)](https://edrewitz.github.io/WxData/aigefs_surface_members)
3. [AIGEFS Ensemble Mean & Ensemble Spread](https://edrewitz.github.io/WxData/aigefs_single)

***Canadian Meteorological Centre***
1. [GDPS](https://edrewitz.github.io/WxData/gdps)
2. [RDPS](https://edrewitz.github.io/WxData/rdps)
3. [HRDPS](https://edrewitz.github.io/WxData/hrdps)
4. [GEPS](https://edrewitz.github.io/WxData/geps)
5. [CanSIPS](https://edrewitz.github.io/WxData/cansips)

***ECMWF Open Data***
1. [ECMWF IFS](https://edrewitz.github.io/WxData/ECMWF_IFS)
2. [ECMWF IFS Ensemble](https://edrewitz.github.io/WxData/ECMWF%20IFS%20Ensemble)
3. [ECMWF AIFS](https://edrewitz.github.io/WxData/ECMWF_AIFS)
4. [ECMWF AIFS Ensemble](https://edrewitz.github.io/WxData/ECMWF%20AIFS%20Ensemble)
5. [ECMWF IFS Wave](https://edrewitz.github.io/WxData/ECMWF_IFS_Wave)
6. [ECMWF IFS Wave Ensemble](https://edrewitz.github.io/WxData/ECMWF%20IFS%20Wave%20Ensemble)
7. [ECMWF High Resolution IFS](https://edrewitz.github.io/WxData/ECMWF%20High%20Res%20IFS)
8. [ECMWF High Resolution IFS Ensemble](https://edrewitz.github.io/WxData/ECMWF%20High%20Resolution%20IFS%20Ensemble)
9. [ECMWF High Resolution IFS Wave](https://edrewitz.github.io/WxData/ECMWF%20High%20Resolution%20IFS%20Wave)
10. [ECMWF High Resolution IFS Wave Ensemble](https://edrewitz.github.io/WxData/ECMWF%20High%20Resolution%20IFS%20Wave%20Ensemble)
11. [ECMWF AIFS Wave](https://edrewitz.github.io/WxData/ECMWF%20AIFS%20Wave)
12. [ECMWF AIFS Wave Ensemble](https://edrewitz.github.io/WxData/ECMWF%20AIFS%20Wave%20Ensemble)

***WOOF-NAM***
1. [WOOF-NAM](https://edrewitz.github.io/WxData/WOOF-NAM)
   
***Real-Time Mesoscale Analysis (RTMA)***
1. [RTMA](https://edrewitz.github.io/WxData/rtma)
2. [RTMA Comparison](https://edrewitz.github.io/WxData/rtma%20comparison)

***NOAA Storm Prediction Center Outlooks/Climate Prediction Center Outlooks/National Weather Service Forecasts***
1. [Get NDFD Grids](https://edrewitz.github.io/WxData/ndfd)
2. [Climate Prediction Center Outlooks](https://edrewitz.github.io/WxData/cpc_outlooks)

***METAR Observations***
1. [METAR Observations](https://edrewitz.github.io/WxData/metars)

***FEMS RAWS Network***
1. [Get Single Station Weather Observations](https://edrewitz.github.io/WxData/single%20raws%20weather%20obs)
2. [Get Single Station Fuels Observations](https://edrewitz.github.io/WxData/single%20raws%20fuels%20obs)
3. [Get Multi Station Weather Observations](https://edrewitz.github.io/WxData/multi%20raws%20weather%20obs)
4. [Get Multi Station Fuels Observations](https://edrewitz.github.io/WxData/multi%20raws%20fuels%20obs)
5. [Get Current Multi Station Weather Observations](https://edrewitz.github.io/WxData/current%20multi%20raws%20weather%20obs)
6. [Get Current Multi Station Fuels Observations](https://edrewitz.github.io/WxData/current%20multi%20raws%20fuels%20obs)
7. [Get Current Multi Station Weather Observations By State](https://edrewitz.github.io/WxData/raws%20weather%20obs%20by%20state)
8. [Get Current Multi Station Fuels Observations By State](https://edrewitz.github.io/WxData/raws%20fuels%20obs%20by%20state)
9. [Get Single Station Weather Forecast](https://edrewitz.github.io/WxData/single%20raws%20weather%20forecast)
10. [Get Single Station NFDRS (Fuels) Forecast](https://edrewitz.github.io/WxData/single%20raws%20nfdrs%20forecast)
11. [Get Multi Station Weather Forecast](https://edrewitz.github.io/WxData/multi%20raws%20weather%20forecast)
12. [Get Multi Station NFDRS (Fuels) Forecast](https://edrewitz.github.io/WxData/multi%20raws%20nfdrs%20forecast)
13. [Get Single Station Meta-Data](https://edrewitz.github.io/WxData/raws%20single%20station%20meta%20data)
14. [Get Multi Station Meta-Data](https://edrewitz.github.io/WxData/raws%20multi%20station%20meta%20data)

***Observed Atmospheric Soundings***
1. [University Of Wyoming Soundings](https://edrewitz.github.io/WxData/wyoming_soundings)

***NEXRAD II Radar Data***
1. [Single Site](https://edrewitz.github.io/WxData/nexrad2_single)
2. [Multi-Site](https://edrewitz.github.io/WxData/nexrad2_multi)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

-----------------------------------------------
#### Archived Data Clients

***Global Forecast System (GFS)***
1. [Archived GFS0P25](https://edrewitz.github.io/WxData/Archived%20GFS0P25)
2. [Archived GFS0P25 Secondary Parameters & Levels](https://edrewitz.github.io/WxData/Archived%20GFS0P25%20Secondary%20Parameters)
3. [Archived GFS0P50](https://edrewitz.github.io/WxData/Archived%20GFS0P50)

***Global Ensemble Forecast System (GEFS)***
1. [Archived GEFS0P50](https://edrewitz.github.io/WxData/Archived%20GEFS0P50)
2. [Archived GEFS0P50 Secondary Parameters & Levels](https://edrewitz.github.io/WxData/Archived%20GEFS0P50%20Secondary%20Parameters)
3. [Archived GEFS0P25](https://edrewitz.github.io/WxData/Archived%20GEFS0P25)

***Climate Forecast System (CFS)***
1. [Archived CFS Pressure](https://edrewitz.github.io/WxData/Archived%20CFS%20Pressure)
2. [Archived CFS Flux](https://edrewitz.github.io/WxData/Archived%20CFS%20Flux)

***Real-Time Mesoscale Analysis (RTMA)***
1. [Archived RTMA](https://edrewitz.github.io/WxData/Archived%20RTMA)

***NEXRAD II Radar Data***
1. [Archived NEXRAD II Single Station Radar Data](https://edrewitz.github.io/WxData/Archived%20NEXRAD%20II%20Single%20Station)
2. [Archived NEXRAD II Multi Station Radar Data](https://edrewitz.github.io/WxData/Archived%20NEXRAD%20II%20Multi%20Station)

***Observed Atmospheric Soundings***
1. [University Of Wyoming Soundings](https://edrewitz.github.io/WxData/wyoming_soundings)

***MADIS QC Station Observation Time Series***
1. [Single Station Time Series](https://edrewitz.github.io/WxData/madis%20single%20station)
2. [Multi Station Time Series](https://edrewitz.github.io/WxData/madis%20multi%20station)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

-----------------------------

#### Command Line Interface & Shell Scripting

***Global Forecast System (GFS)***
1. [GFS0P25](https://edrewitz.github.io/WxData/GFS0P25%20CLI)
2. [GFS0P50](https://edrewitz.github.io/WxData/GEFS0P50%20CLI)

***AI Global Forecast System (AIGFS)***
1. [AIGFS](https://edrewitz.github.io/WxData/AI%20GFS%20CLI)

***Climate Forecast System (CFS)***
1. [CFS Pressure](https://edrewitz.github.io/WxData/CFS%20Pressure%20CLI)
2. [CFS Flux](https://edrewitz.github.io/WxData/CFS%20Flux%20CLI)

***Hybrid Global Ensemble Forecast System (HGEFS)***
1. [HGEFS](https://edrewitz.github.io/WxData/HGEFS%20CLI)

***Global Ensemble Forecast System (GEFS)***
1. [GEFS0P50](https://edrewitz.github.io/WxData/GEFS0P50%20CLI)
2. [GEFS0P25](https://edrewitz.github.io/WxData/GEFS0P25%20CLI)

***AI Global Ensemble Forecast System (AIGEFS)***
1. [AIGEFS](https://edrewitz.github.io/WxData/AI%20GEFS%20CLI)

***Canadian Meteorological Centre***
1. [GDPS](https://edrewitz.github.io/WxData/GDPS%20CLI)
2. [RDPS](https://edrewitz.github.io/WxData/RDPS%20CLI)
3. [HRDPS](https://edrewitz.github.io/WxData/HRDPS%20CLI)
4. [GEPS](https://edrewitz.github.io/WxData/GEPS%20CLI)
5. [CanSIPS](https://edrewitz.github.io/WxData/CANSIPS%20CLI)

***ECMWF Open Data***
1. [ECMWF IFS](https://edrewitz.github.io/WxData/ECMWF%20IFS%20CLI)
2. [ECMWF AIFS](https://edrewitz.github.io/WxData/ECMWF%20AIFS%20CLI)

***Real-Time Mesoscale Analysis (RTMA)***
1. [RTMA](https://edrewitz.github.io/WxData/RTMA%20CLI)

***WOOF-NAM***
1. [WOOF-NAM](https://edrewitz.github.io/WxData/WOOF-NAM%20CLI)

***NOAA Storm Prediction Center Outlooks/National Weather Service Forecasts***
1. [Get NDFD Grids](https://edrewitz.github.io/WxData/NDFD%20CLI)

***NEXRAD II Radar Data***
1. [NEXRAD II Radar Data](https://edrewitz.github.io/WxData/NEXRAD%20II%20CLI)

***Observed Atmospheric Soundings***
1. [University Of Wyoming Soundings](https://edrewitz.github.io/WxData/Observed%20Soundings%20CLI)

***METAR Observations***
1. [METAR Observations](https://edrewitz.github.io/WxData/METAR%20CLI)

***MADIS QC Station Observation Time Series***
1. [MADIS](https://edrewitz.github.io/WxData/MADIS%20CLI)



[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

-----------------------------

#### Post-Processors

***GFS Post-Processing***
1. [Primary GFS](https://edrewitz.github.io/WxData/Primary%20GFS%20Post%20Processing)
2. [Secondary GFS](https://edrewitz.github.io/WxData/Secondary%20GFS%20Post%20Processing)

***AIGFS Post-Processing***
1. [AIGFS](https://edrewitz.github.io/WxData/aigfs_post_processing)

***CFS Post-Processing***
1. [CFS Pressure](https://edrewitz.github.io/WxData/cfs_pressure_post_processing)
2. [CFS Flux](https://edrewitz.github.io/WxData/cfs_flux_post_processing)

***GEFS Post-Processing***
1. [Primary GEFS](https://edrewitz.github.io/WxData/Primary%20GEFS%20Post-Processing)
2. [Secondary GEFS](https://edrewitz.github.io/WxData/Secondary%20GEFS%20Post%20Processing)

***AIGEFS Post-Processing***
1. [AIGEFS Members](https://edrewitz.github.io/WxData/aigefs_members_post_processing)
2. [AIGEFS Single](https://edrewitz.github.io/WxData/aigefs_single_post_processing)

***HGEFS Post-Processing***
1. [HGEFS](https://edrewitz.github.io/WxData/hgefs_post_processing)

***ECMWF Post-Processing***
1. [ECMWF IFS and IFS Ensemble](https://edrewitz.github.io/WxData/ECMWF%20IFS%20Post%20Processing)
2. [ECMWF AIFS and AIFS Ensemble](https://edrewitz.github.io/WxData/ECMWF%20AIFS%20Post%20Processing)
3. [ECMWF IFS Wave and IFS Wave Ensemble](https://edrewitz.github.io/WxData/ECMWF%20IFS%20Wave%20Post%20Processing)

***WOOF-NAM***
1. [WOOF-NAM](https://edrewitz.github.io/WxData/WOOF-NAM%20Post%20Processing)

***Real-Time Mesoscale Analysis Post-Processing***
1. [RTMA](https://edrewitz.github.io/WxData/RTMA%20Post%20Processing)

***CMC Post Processing***
1. [GDPS](https://edrewitz.github.io/WxData/gdps%20processing)
2. [RDPS](https://edrewitz.github.io/WxData/rdps%20processing)
3. [HRDPS](https://edrewitz.github.io/WxData/hrdps%20processing)
4. [GEPS](https://edrewitz.github.io/WxData/geps%20processing)
5. [CanSIPS](https://edrewitz.github.io/WxData/cansips%20processing)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

-----------------------------------------------

#### Raw Data Clients

***Custom Gridded Data***

1. [Gridded Data Client](https://edrewitz.github.io/WxData/get_gridded_data)

***Custom CSV Data***

2. [CSV Data Client](https://edrewitz.github.io/WxData/get_csv_data)

***Custom Excel Data***

3. [Excel Data Client](https://edrewitz.github.io/WxData/get_excel_data)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------------------------------

#### Data Querying Tools

***Pixel Query***
1. [pixel_query](https://edrewitz.github.io/WxData/pixel_query)

***Line Query***
1. [line_query](https://edrewitz.github.io/WxData/line_query)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

--------------------------------------------------

#### Data Transformation & Gap Filling Tools

***Cyclic Points For Hemispheric Plots***
1. [Cyclic Points](https://edrewitz.github.io/WxData/cyclic_point)

***Shifting Longitude From 0 to 360 --> -180 to 180***
1. [shift_longitude](https://edrewitz.github.io/WxData/shift_longitude)

***Linear Anti-Aliasing Between Two Points***
1. [linear_anti_aliasing](https://edrewitz.github.io/WxData/linear_anti_aliasing)

***GRIB2 to NETCDF***
1. [GRIB2 to NETCDF](https://edrewitz.github.io/WxData/grib%20to%20netcdf)

[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

------------------------------------------

#### Automated Python Workflow Tools

***Running External Python Scripts In Your Workflow***

1. [run_external_scripts](https://edrewitz.github.io/WxData/run_external_scripts)

2. [commit_and_push](https://edrewitz.github.io/WxData/commit%20and%20push)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------

#### Open-Meteo API

##### Weather Forecasts 
###### ***Current Weather***
1. [Current Weather](https://edrewitz.github.io/WxData/open%20meteo%20api%20current%20weather)

***National Oceanic and Atmospheric Administrationn (NOAA)***
1. [GFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20gfs)
2. [GEFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20gefs)
3. [AIGFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20aigfs)
4. [AIGEFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20aigefs)
5. [HGEFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20hgefs)
6. [NBM](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20nbm)
7. [RRFS North America](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20rrfs%20north%20america)
8. [RRFS CONUS](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20rrfs%20conus)
9. [RRFS CONUS 15-Minute](https://edrewitz.github.io/WxData/open%20meteo%20api%20noaa%20rrfs%20conus%2015%20minute)

***European Centre for Medium-Range Weather Forecasts (ECMWF)***
1. [IFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20ifs)
2. [AIFS](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20aifs)
3. [IFS HRES](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20ifs%20hres)
4. [IFS Ensemble](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20ifs%20ens)
5. [AIFS Ensemble](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20aifs%20ens)

***Canadian Meteorological Centre (CMC)***
1. [GEM](https://edrewitz.github.io/WxData/open%20meteo%20api%20cmc%20gem)
2. [GEM Ensemble](https://edrewitz.github.io/WxData/open%20meteo%20api%20cmc%20gem%20ens)

***Deutscher Wetterdienst (DWD)***
1. [ICON](https://edrewitz.github.io/WxData/open%20meteo%20api%20dwd%20icon)
2. [ICON EPS](https://edrewitz.github.io/WxData/open%20meteo%20api%20dwd%20icon%20eps)

***Meteo-France***
1. [ARPEGE](https://edrewitz.github.io/WxData/open%20meteo%20api%20meteo%20france%20arpege)

***Japan Meteorological Agency (JMA)***
1. [JMA](https://edrewitz.github.io/WxData/open%20meteo%20api%20jma%20jma)

***UK Met Office (UKMO)***
1. [UKMO Global Ensemble](https://edrewitz.github.io/WxData/open%20meteo%20api%20ukmo%20global%20ens)

***Google***
1. [Weather Next 2 All Ensemble Members](https://edrewitz.github.io/WxData/open%20meteo%20api%20google%20weather%20next%202%20members)
2. [Weather Next 2 Ensemble Mean](https://edrewitz.github.io/WxData/open%20meteo%20api%20google%20weather%20next%202%20ensemble%20mean)

##### Marine Forecasts

***National Oceanic and Atmospheric Administrationn (NOAA)***
1. [GFS0P25 Wave Forecasts](https://edrewitz.github.io/WxData/open%20meteo%20api%20gfs0p25%20wave)
2. [GFS0P16 Wave Forecasts](https://edrewitz.github.io/WxData/open%20meteo%20api%20gfs0p16%20wave)

***European Centre for Medium-Range Weather Forecasts (ECMWF)***
1. [ECMWF Wave Model](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20wam)
2. [ECMWF Wave Model 0.25 Degree](https://edrewitz.github.io/WxData/open%20meteo%20api%20ecmwf%20wam%200p25)

***Meteo-France***
1. [Meteo-France Wave Model](https://edrewitz.github.io/WxData/open%20meteo%20api%20meteo%20france%20wave)
2. [Meteo-France Ocean Currents Model](https://edrewitz.github.io/WxData/open%20meteo%20api%20meteo%20france%20ocean%20currents)

***Deutscher Wetterdienst (DWD)***
1. [European Domain Wave Model](https://edrewitz.github.io/WxData/open%20meteo%20api%20ewam)
2. [Global Domian Wave Model](https://edrewitz.github.io/WxData/open%20meteo%20api%20gwam)

##### Seasonal Forecasts

***Daily Forecasts***
1. [ECMWF EC46 + SEAS5 Ensemble Members](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec46%20seas5%20daily)
2. [ECMWF EC46 Ensemble Members](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec46%20daily)
3. [ECMWF SEAS5 Ensemble Members](https://edrewitz.github.io/WxData/open%20meteo%20api%20seas5%20daily)
4. [ECMWF EC46 + SEAS5 Ensemble Mean](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec46%20seas5%20daily%20ensemble%20mean)
5. [ECMWF EC46 Ensemble Mean](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec46%20daily%20ensemble%20mean)
6. [ECMWF SEAS5 Ensemble Mean](https://edrewitz.github.io/WxData/open%20meteo%20api%20seas5%20daily%20ensemble%20mean)

***Weekly Forecasts***
1. [ECMWF EC46 Mean & Anomaly](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec46%20weekly%20mean%20anomaly)

***Monthly Forecasts***
1. [ECMWF SEAS5 Mean & Anomaly](https://edrewitz.github.io/WxData/open%20meteo%20api%20seas5%20monthly%20mean%20anomaly)

##### Climate Reanalysis & Forecasts
1. [CMCC-CM2-VHR4](https://edrewitz.github.io/WxData/open%20meteo%20api%20cmcc_cm2_vhr4%20forecasts)
2. [FGOALS_f3_H](https://edrewitz.github.io/WxData/open%20meteo%20api%20fgoals_f3_h%20forecasts)
3. [HiRAM_SIT_HR](https://edrewitz.github.io/WxData/open%20meteo%20api%20hiram_sit_hr%20forecasts)
4. [MRI_AGCM3_2_S](https://edrewitz.github.io/WxData/open%20meteo%20api%20mri_agcm3_2_s%20forecasts)
5. [EC_Earth3P_HR](https://edrewitz.github.io/WxData/open%20meteo%20api%20ec_earth3p_hr%20forecasts)
6. [MPI_ESM1_2_XR](https://edrewitz.github.io/WxData/open%20meteo%20api%20mpi_esm1_2_xr%20forecasts)
7. [NICAM16_8S](https://edrewitz.github.io/WxData/open%20meteo%20api%20nicam16_8s%20forecasts)

##### Air Quality Forecasts
1. [CAMS](https://edrewitz.github.io/WxData/open%20meteo%20api%20air%20quality)

##### Solar Radiation Forecasts
1. [Solar Radiation Forecast](https://edrewitz.github.io/WxData/open%20meteo%20api%20solar%20radiation)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------

#### Air Now API

***Observations***
1. [Get Current Data Bounding Box](https://edrewitz.github.io/WxData/air%20now%20api%20observations)
2. [Get Historical Data Bounding Box](https://edrewitz.github.io/WxData/air%20now%20api%20historical%20observations)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------

## WxData Tutorials

<img src="https://github.com/edrewitz/WxData/blob/main/icons/logos.png?raw=true" width="400" height="400" alt="Alt text" />

[***Jupyter Lab***](https://github.com/edrewitz/WxData-Jupyter-Lab#wxdata-jupyter-lab-tutorials)

[***Command Line Interface***](https://github.com/edrewitz/WxData-Shell)


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------------------

## Server List

<img src="https://github.com/edrewitz/WxData/blob/main/icons/server%20rotation.png?raw=true" width="600" height="400" alt="Alt text" /> 

**Real-Time Data Server List**

| Client | NOAA/NCEP/NOMADS | ECMWF Open-Data | Amazon Web Services | Google Cloud | NOAA/NWS/FTP | MSC Open Data | University of Wyoming | NOAA/AWC | USDA/FEMS | NOAA MADIS |
| -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- |   
| GFS0P25  |Y|N|Y|Y|N|N|N|N|N|N|
| GFS0P25 Secondary Levels & Parameters  |Y|N|Y|Y|N|N|N|N|N|N| 
| GFS0P50  |Y|N|Y|Y|N|N|N|N|N|N|
| GEFS0P50  |Y|N|Y|Y|N|N|N|N|N|N|
| GEFS0P50 Secondary Levels & Parameters  |Y|N|Y|Y|N|N|N|N|N|N|
| GEFS0P25  |Y|N|Y|Y|N|N|N|N|N|N|
| ECMWF IFS |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF High Resolution IFS |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF IFS Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF High Resolution IFS Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF IFS Wave |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF High Resolution IFS Wave |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF IFS Wave Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF High Resolution IFS Wave Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF AIFS |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF AIFS Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF AIFS Wave |N|Y|Y|Y|N|N|N|N|N|N|
| ECMWF AIFS Wave Ensemble |N|Y|Y|Y|N|N|N|N|N|N|
| NOAA/NWS NDFD Grids |N|N|Y|N|Y|N|N|N|N|N|
| RTMA |Y|N|Y|N|N|N|N|N|N|N|
| AIGFS |Y|N|Y|N|N|N|N|N|N|N|
| AIGEFS Pressure Members |Y|N|Y|N|N|N|N|N|N|N|
| AIGEFS Surface Members |Y|N|Y|N|N|N|N|N|N|N|
| AIGEFS Single (Ensemble Statistics) |Y|N|N|N|N|N|N|N|N|N|
| HGEFS |Y|N|N|N|N|N|N|N|N|N|
| CFS |Y|N|Y|N|N|N|N|N|N|N|
| GDPS |N|N|N|N|N|Y|N|N|N|N|
| RDPS |N|N|N|N|N|Y|N|N|N|N|
| HRDPS |N|N|N|N|N|Y|N|N|N|N|
| GEPS |N|N|N|N|N|Y|N|N|N|N|
| CanSIPS |N|N|N|N|N|Y|N|N|N|N|
| NEXRAD II Radar |N|N|Y|N|N|N|N|N|N|N| 
| Observed Soundings |N|N|N|N|N|N|Y|N|N|N|
| METAR Observations |N|N|N|N|N|N|N|Y|N|N|
| RAWS Observations & Forecasts |N|N|N|N|N|N|N|N|Y|N|
| NFDRS Data |N|N|N|N|N|N|N|N|Y|N|
| MADIS Single Station Time Series |N|N|N|N|N|N|N|N|N|Y|
| MADIS Multi Station Time Series |N|N|N|N|N|N|N|N|N|Y|

**Archived Data Server List**

| Client | Amazon Web Services | Google Cloud | University of Wyoming | USDA/FEMS |
| -------- | -------- | -------- |  -------- |  -------- |
| GFS0P25  |Y|Y|N|N|
| GFS0P25 Secondary Levels & Parameters  |Y|Y|N|N|
| GFS0P50  |Y|Y|N|N|
| GEFS0P50  |Y|Y|N|N|
| GEFS0P50 Secondary Levels & Parameters  |Y|Y|N|N|
| GEFS0P25  |Y|Y|N|N|
| RTMA |Y|N|N|N|
| CFS |Y|N|N|N|
| NEXRAD II Radar |Y|N|N|N|
| Observed Soundings |N|N|Y|N|
| RAWS Observations |N|N|N|Y|


[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)

---------------------------------------------------------
    
## Importing Functions from WxData

```python
"""
***********************************************************************************************


************  This section hosts the Archived Model Data Clients ******************************


***********************************************************************************************
"""

# Global Forecast System (GFS)
# - GFS 0.25x0.25 Degree Primary Parameters
# - GFS 0.25x0.25 Degree Secondary Parameters
# - GFS 0.5x0.5 Degree
from wxdata.archived_data.model_data.noaa.gfs.gfs import(
    get_archived_gfs_0p25,
    get_archived_gfs_0p25_secondary_parameters,
    get_archived_gfs_0p50
)

# Global Ensemble Forecast System (GEFS)
# - GEFS 0.5x0.5 Degree Primary Parameters
# - GEFS 0.5x0.5 Degree Secondary Parameters
# - GEFS 0.25x0.25 Degree
from wxdata.archived_data.model_data.noaa.gefs.gefs import(
    get_archived_gefs_0p50,
    get_archived_gefs_0p50_secondary_parameters,
    get_archived_gefs_0p25
)

# Climate Forecast System (CFS)
# - CFS Flux Products
# - CFS Pressure Products
from wxdata.archived_data.model_data.noaa.cfs.cfs import(
    get_archived_cfs_flux,
    get_archived_cfs_pressure
)

# Real-Time Mesoscale Analysis (RTMA)
from wxdata.archived_data.model_data.noaa.rtma.rtma import get_archived_rtma

"""

***********************************************************************************************


************  This section hosts the Archived Radar Data Clients ******************************


***********************************************************************************************
"""


from wxdata.archived_data.radar_data.nexrad2 import(
    download_archived_single_station_nexrad2_radar_data,
    download_archived_multi_station_nexrad2_radar_data
)

"""

***********************************************************************************************


************  This section hosts the Model Data Clients (Latest Data). ************************


***********************************************************************************************
"""

##############
#### NOAA ####
##############
# Global Forecast System (GFS)
# - GFS 0.25x0.25 Degree Primary Parameters
# - GFS 0.25x0.25 Degree Secondary Parameters
# - GFS 0.5x0.5 Degree
from wxdata.model_data.noaa.gfs.gfs import(
    gfs_0p25,
    gfs_0p25_secondary_parameters,
    gfs_0p50
)

# AI Global Forecast System (AIGFS)
from wxdata.model_data.noaa.aigfs.aigfs import aigfs

# Hybrid Global Ensemble Forecast System (HGEFS)
from wxdata.model_data.noaa.hgefs.hgefs import hgefs_mean_spread

# Global Ensemble Forecast System (GEFS)
# - GEFS 0.5x0.5 Degree Primary Parameters
# - GEFS 0.5x0.5 Degree Secondary Parameters
# - GEFS 0.25x0.25 Degree
from wxdata.model_data.noaa.gefs.gefs import(
    gefs_0p50,
    gefs_0p50_secondary_parameters,
    gefs_0p25
)

# Climate Forecast System (CFS)
# - CFS Flux Products
# - CFS Pressure Products
from wxdata.model_data.noaa.cfs.cfs import(
    cfs_flux,
    cfs_pressure
)

# AI Global Ensemble Forecast System (AIGEFS)
# - AIGEFS Pressure Members (Pressure Level Variables)
# - AIGEFS Surface Members (Surface Level Variables)
# - AIGEFS Single (AIGEFS Ensemble Mean & AIGEFS Ensemble Spread)
from wxdata.model_data.noaa.aigefs.aigefs import(
    aigefs_pressure_members,
    aigefs_surface_members,
    aigefs_single
)

# Real-Time Mesoscale Analysis (RTMA)
# - RTMA Latest 
# - RTMA Comparison Between Two Times 
from wxdata.model_data.noaa.rtma.rtma import(
    rtma, 
    rtma_comparison
)

##############################################################
# European Centre for Medium-Range Weather Forecasts (ECMWF) #
##############################################################
# - ECMWF IFS (0.25x0.25 Degree)
# - ECMWF IFS Ensemble (0.25x0.25 Degree)
# - ECMWF AIFS (0.25x0.25 Degree)
# - ECMWF AIFS Ensemble (0.25x0.25 Degree)
# - ECMWF IFS Wave (0.25x0.25 Degree)
# - ECMWF IFS Wave Ensemble (0.25x0.25 Degree)
# - ECMWF AIFS Wave (0.25x0.25 Degree)
# - ECMWF AIFS Wave Ensemble (0.25x0.25 Degree)
# - ECMWF High Resolution IFS (0.10x0.10 Degree)
# - ECMWF High Resolution IFS Ensemble (0.10x0.10 Degree)
# - ECMWF High Resolution IFS Wave (0.10x0.10 Degree)
# - ECMWF High Resolution IFS Wave Ensemble (0.10x0.10 Degree)
from wxdata.model_data.ecmwf.ecmwf import(
    ecmwf_ifs,
    ecmwf_ifs_ens,
    ecmwf_aifs,
    ecmwf_aifs_ens,
    ecmwf_ifs_wave,
    ecmwf_ifs_wave_ens,
    ecmwf_aifs_wave,
    ecmwf_aifs_wave_ens,
    ecmwf_high_res_ifs,
    ecmwf_high_res_ifs_ens,
    ecmwf_high_res_ifs_wave,
    ecmwf_high_res_ifs_wave_ens
)

##################################
# Canadian Meteorological Center #
##################################
# - Canadian Global Deterministic Prediction System (GDPS)
# - Canadian Regional Deterministic Prediction System (RDPS)
# - Canadian High Resolution Deterministic Prediction System (HRDPS)
# - Canadian Global Ensemble Prediction System (GEPS)
# - Canadian Seasonal to Inter-annual Prediction System (CanSIPS) Forecasts
# - Canadian Seasonal to Inter-annual Prediction System (CanSIPS) Hindcasts
from wxdata.model_data.cmc.gdps.gdps import gdps
from wxdata.model_data.cmc.rdps.rdps import rdps
from wxdata.model_data.cmc.hrdps.hrdps import hrdps
from wxdata.model_data.cmc.geps.geps import geps
from wxdata.model_data.cmc.cansips.forecast.cansips_forecast import cansips_forecast
from wxdata.model_data.cmc.cansips.hindcast.cansips_hindcast import cansips_hindcast

##################
# Recast Systems #
##################
# - WOOF-NAM
from wxdata.model_data.recast_systems.woof_nam.woof_nam import woof_nam


"""
********************************************************************************


************  This section hosts the Fuels Data Clients.  **********************


********************************************************************************
"""

# FEMS RAWS Network
# - Single Station Weather Observations
# - Single Station Fuels Observations
# - Multi Station Weather Observations
# - Multi Station Fuels Observations
# - Current Weather Observations - Multi Station
# - Current Fuels Observations - Multi Station
# - Current Weather Observations - All Stations By State
# - Current Fuels Observations - All Stations By State
# - Single Station NFDRS Forecast
# - Multi Station NFDRS Forecast
# - Single Station Weather Forecast
# - Multi Station Weather Forecast
from wxdata.fuels_data.fems.observations import(
    get_single_raws_station_weather_observations,
    get_single_raws_station_fuels_observations,
    get_multi_raws_station_weather_observations,
    get_multi_raws_station_fuels_observations,
    get_current_multi_raws_station_weather_observations,
    get_current_multi_raws_station_fuels_observations,
    get_current_all_raws_station_weather_observations,
    get_current_all_raws_station_fuels_observations,
    get_single_raws_station_nfdrs_forecast,
    get_multi_raws_station_nfdrs_forecast,
    get_single_raws_station_weather_forecast,
    get_multi_raws_station_weather_forecast
)

# FEMS RAWS Network
# - Single Station Meta Data
# - Multi Station Meta Data
from wxdata.fuels_data.fems.meta_data import(
    get_single_raws_station_meta_data,
    get_multi_raws_station_meta_data
)


"""
********************************************************************************


************  This section hosts the Gridded Forecast Data Clients.  ***********


********************************************************************************
"""

# NOAA 
# - Storm Prediction Center Outlooks
# - Climate Prediction Center Outlooks
# - National Weather Service Forecasts
from wxdata.gridded_forecasts.noaa.nws.nws import(
    get_ndfd_grids,
    get_cpc_outlook
)

"""
*****************************************************************************


************  This section hosts the Observational Data Clients. ************


*****************************************************************************
"""

# Observed Upper-Air Soundings
# (University of Wyoming Database)
from wxdata.observational_data.soundings.wyoming_soundings import get_observed_sounding_data

# METAR Observational Data (From NOAA)
from wxdata.observational_data.metars.metar_obs import download_metar_data

# NEXRAD2 Radar Data
# - NEXRAD2 Radar Single Station
# - NEXRAD2 Radar Multi Station
from wxdata.observational_data.radar.nexrad2 import(
    download_current_single_station_nexrad2_radar_data,
    download_current_multi_station_nexrad2_radar_data
)

# MADIS
# - Single Station Time Series
# - Multi-Station Time Series
from wxdata.observational_data.madis.get_madis_data import(
    madis_single_station_timeseries,
    madis_multi_station_timeseries
)

"""
*********************************************************************************


************  This section hosts the Model Data Processors. *********************


*********************************************************************************
"""


# Global Forecast System (GFS)
import wxdata.post_processors.gfs_post_processing as gfs_post_processing

# AI Global Forecast System (AIGFS)
import wxdata.post_processors.aigfs_post_processing as aigfs_post_processing

# Hybrid Global Ensemble Forecast System (HGEFS)
import wxdata.post_processors.hgefs_post_processing as hgefs_post_processing

# Global Ensemble Forecast System (GEFS)
import wxdata.post_processors.gefs_post_processing as gefs_post_processing

# AI Global Ensemble Forecast System (AIGEFS)
import wxdata.post_processors.aigefs_post_processing as aigefs_post_processing

# European Centre for Medium-Range Weather Forecasts (ECMWF)
import wxdata.post_processors.ecmwf_post_processing as ecmwf_post_processing

# Climate Forecast System (CFS)
import wxdata.post_processors.cfs_post_processing as cfs_post_processing

# Canadian Meteorological Center Gridded Models
# - Canadian Global Deterministic Prediction System (GDPS)
# - Canadian Regional Deterministic Prediction System (RDPS)
# - Canadian High Resolution Deterministic Prediction System (HRDPS)
# - Canadian Global Ensemble Prediction System (GEPS)
# - Canadian Seasonal to Inter-annual Prediction System (CanSIPS) Forecast
# - Canadian Seasonal to Inter-annual Prediction System (CanSIPS) Hindcast
import wxdata.post_processors.cmc_post_processing as cmc_post_processing

# Real-Time Mesoscale Analysis (RTMA)
from wxdata.post_processors.rtma_post_processing import process_rtma_data

# WOOF-NAM
from wxdata.post_processors.woof_nam_post_processing import woof_nam_post_processing


"""
****************************************************************************************************************


************  This section hosts the Data Querying/Transforming Tools & Automation Tools. **********************


****************************************************************************************************************
"""

# WxData function using cartopy to make cyclic points
# This is for users who wish to make graphics that cross the -180/180 degree longitude line
# This is commonly used for Hemispheric graphics
# Function that converts the longitude dimension in an xarray.array 
# From 0 to 360 to -180 to 180
from wxdata.utils.coords import(
    cyclic_point,
    shift_longitude
)

# Functions to pixel query and query pixels along a line between points A and B
# Function to interpolate to n amount of points in between x and y values respectively
from wxdata.utils.tools import(
    pixel_query,
    line_query,
    linear_anti_aliasing
)

# This function executes a list of Python scripts in the order the user lists them
from wxdata.utils.scripts import run_external_scripts

# This function commmits and pushes folders to GitHub
from wxdata.utils.git import commit_and_push

# This function transforms an xarray.array in GRIB2 format to netCDF4 format and writes a netCDF (.nc) file to a user-specified file path. 
from wxdata.utils.transforms import grib_to_netcdf

"""
***************************************************************************


************  This section hosts the Raw Data Clients. ********************


***************************************************************************
"""

# These are the wxdata HTTPS Clients with full VPN/PROXY Support
# Client List:
#  - get_gridded_data()
#  - get_csv_data()
#  - get_excel_data()
#  - get_aws_open_data()
#  - byte_range_request()
import wxdata.client.client as client

"""
***********************************************************************************


************  This section hosts the API Interface Clients. ***********************


***********************************************************************************
"""
#######################
### Open-Meteo API ###
#######################

# Open-Meteo API: https://open-meteo.com/

### Weather Forecasts ###

# - NOAA/NCEP Models
# - ECMWF Models
# - Deutscher Wetterdienst (DWD) Models
# - Meteo-France Models
# - CMC Models
# - Japan Meteorological Agency (JMA) Models
# - UK Met Office (UKMO)
# - Current Weather (Model Mosaic)
# - Google (Weather Next 2 Ensemble)
import wxdata.api.open_meteo_api.weather_forecasts.noaa as open_meteo_api_noaa
import wxdata.api.open_meteo_api.weather_forecasts.ecmwf as open_meteo_api_ecmwf
import wxdata.api.open_meteo_api.weather_forecasts.dwd as open_meteo_api_dwd
import wxdata.api.open_meteo_api.weather_forecasts.meteo_france as open_meteo_api_meteo_france
import wxdata.api.open_meteo_api.weather_forecasts.cmc as open_meteo_api_cmc
import wxdata.api.open_meteo_api.weather_forecasts.jma as open_meteo_api_jma
import wxdata.api.open_meteo_api.weather_forecasts.ukmo as open_meteo_api_ukmo
import wxdata.api.open_meteo_api.weather_forecasts.current_weather as open_meteo_api_current_weather
import wxdata.api.open_meteo_api.weather_forecasts.google as open_meteo_api_google

### Seasonal Forecasts (ECMWF EC46 & SEAS5) ###

# - Daily Data (EC46 & SEAS5)
# - Weekly Data (EC46)
# - Monthly Data (SEAS5)
import wxdata.api.open_meteo_api.seasonal_forecasts.ecmwf_daily as open_meteo_api_ecmwf_seasonal_forecasts_daily
import wxdata.api.open_meteo_api.seasonal_forecasts.ecmwf_weekly as open_meteo_api_ecmwf_seasonal_forecasts_weekly
import wxdata.api.open_meteo_api.seasonal_forecasts.ecmwf_monthly as open_meteo_api_ecmwf_seasonal_forecasts_monthly

### Climate Data ###
import wxdata.api.open_meteo_api.climate.climate_data as open_meteo_api_climate_data

### Air Quality Information ###
import wxdata.api.open_meteo_api.air_quality.cams as open_meteo_api_air_quality

### Marine Forecasts ###
# - Meteo-France
# - Deutscher Wetterdienst (DWD)
# - ECMWF
# - NOAA
import wxdata.api.open_meteo_api.marine_forecasts.meteo_france as open_meteo_api_meteo_france_marine
import wxdata.api.open_meteo_api.marine_forecasts.dwd as open_meteo_api_dwd_marine
import wxdata.api.open_meteo_api.marine_forecasts.ecmwf as open_meteo_api_ecmwf_marine
import wxdata.api.open_meteo_api.marine_forecasts.noaa as open_meteo_api_noaa_marine

### Solar Radiation Forecasts ### 
import wxdata.api.open_meteo_api.solar_radiation.solar_radiation as open_meteo_api_solar_radiation

###################
### Air-Now API ###
###################

# Air-Now API: https://docs.airnowapi.org/

# - Observations
import wxdata.api.airnow_api.observations as air_now_observations

```
-------------------------------------------

## Citations

**MetPy**: May, R. M., Goebbert, K. H., Thielen, J. E., Leeman, J. R., Camron, M. D., Bruick, Z.,
    Bruning, E. C., Manser, R. P., Arms, S. C., and Marsh, P. T., 2022: MetPy: A
    Meteorological Python Library for Data Analysis and Visualization. Bull. Amer. Meteor.
    Soc., 103, E2273-E2284, https://doi.org/10.1175/BAMS-D-21-0125.1.

**xarray**: Hoyer, S., Hamman, J. (In revision). Xarray: N-D labeled arrays and datasets in Python. Journal of Open Research Software.

**cartopy**: Phil Elson, Elliott Sales de Andrade, Greg Lucas, Ryan May, Richard Hattersley, Ed Campbell, Andrew Dawson, Bill Little, Stephane Raynaud, scmc72, Alan D. Snow, Ruth Comer, Kevin Donkers, Byron Blay, Peter Killick, Nat Wilson, Patrick Peglar, lgolston, lbdreyer, … Chris Havlin. (2023). SciTools/cartopy: v0.22.0 (v0.22.0). Zenodo. https://doi.org/10.5281/zenodo.8216315

**NumPy**: Harris, C.R., Millman, K.J., van der Walt, S.J. et al. Array programming with NumPy. Nature 585, 357–362 (2020). DOI: 10.1038/s41586-020-2649-2. (Publisher link).

**Pandas**: Pandas: McKinney, W., & others. (2010). Data structures for statistical computing in python. In Proceedings of the 9th Python in Science Conference (Vol. 445, pp. 51–56).

**dask**: Dask Development Team (2016). Dask: Library for dynamic task scheduling. URL http://dask.pydata.org

**cfgrib**: Author: ECMWF, Year: (2025), Title: cfgrib: A Python interface to map GRIB files to xarray, Source: https://github.com/ecmwf/cfgrib 

**requests**: K. Reitz, "Requests: HTTP for Humans". Available: https://requests.readthedocs.io/.

**Beautiful Soup**: Richardson, L. (2025). Beautiful Soup (Version 4.14.3) [Computer software]. https://www.crummy.com/software/BeautifulSoup/

**shapeography**: Eric J. Drewitz. (2026). edrewitz/shapeography: shapeography 1.0 Released (shapeography1.0). Zenodo. https://doi.org/10.5281/zenodo.18676845

**geopandas**: Kelsey Jordahl, Joris Van den Bossche, Martin Fleischmann, Jacob Wasserman, James McBride, Jeffrey Gerard, … François Leblanc. (2020, July 15). geopandas/geopandas: v0.8.1 (Version v0.8.1). Zenodo. http://doi.org/10.5281/zenodo.3946761

**tqdm**: da Costa-Luis, (2019). tqdm: A Fast, Extensible Progress Meter for Python and CLI. Journal of Open Source Software, 4(37), 1277, https://doi.org/10.21105/joss.01277

**ecmwf-opendata**: European Centre for Medium-Range Weather Forecasts (2026). ecmwf-opendata[Computer software]. GitHub. https://github.com/ecmwf/ecmwf-opendata

**openpyxl**: Gazoni, E., & Clark, C. (2024). openpyxl: A Python library to read/write Excel 2010 xlsx/xlsm/xltx/xltm files (Version 3.1.5) [Computer software]. https://openpyxl.readthedocs.io/

**pyart**: Helmus, J.J. & Collis, S.M., (2016). The Python ARM Radar Toolkit (Py-ART), a Library for Working with Weather Radar Data in the Python Programming Language. Journal of Open Research Software. 4(1), p.e25. DOI: 10.5334/jors.119.

----------------------------------------------------------

## Data Sources

1) [National Oceanic and Atmospheric Administration/National Center for Environmental Prediction](https://nomads.ncep.noaa.gov/)

2) [European Centre for Medium-Range Weather Forecasts](https://data.ecmwf.int/forecasts/)

3) [University of Wyoming](http://www.weather.uwyo.edu/upperair/sounding.shtml)

4) [National Oceanic and Atmospheric Administration/National Weather Service](https://tgftp.nws.noaa.gov/)

5) [National Oceanic and Atmospheric Administration/Aviation Weather Center](https://aviationweather.gov/)

6) [National Oceanic and Atmospheric Administration/Climate Prediction Center](https://www.cpc.ncep.noaa.gov/products/GIS/GIS_DATA/us_tempprcpfcst/index.php)

7) [Applied Climate Information System (ACIS)](https://www.rcc-acis.org/docs_webservices.html)

8) [USDA Fire Environment Mapping System](https://fems.fs2c.usda.gov/download)

9) [Open-Meteo API](https://open-meteo.com/)

10) [Air Now API](https://docs.airnowapi.org/webservices)

11) [Canadian Meteorological Centre](https://dd.weather.gc.ca/)

12) [Amazon Web Services](https://aws.amazon.com/)

13) [Google Cloud](https://cloud.google.com/)

14) [Recast Systems Open-Source WOOF-NAM](https://woof-nam.recastsystems.com/index.html)

15) [National Oceanic and Atmospheric Administration MADIS](https://madis-data.ncep.noaa.gov/public/sfcdump.html)

[***Return To Table Of Contents***](https://edrewitz.github.io/WxData/#table-of-contents)



























