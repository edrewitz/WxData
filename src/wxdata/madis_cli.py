"""
This file is the command-line interface tool for accessing the MADIS API.

Command Line Use: `wxdata-madis **args`

(C) Eric J. Drewitz 2025-2026
"""

import click as _click
import os as _os
import sys as _sys
import platform as _platform
current_os = _platform.system()

from wxdata.observational_data.madis.get_madis_data import(
    madis_single_station_timeseries as _fetch_madis_single,
    madis_multi_station_timeseries as _fetch_madis_multiple
)

def _command_error_message():
    
    """Error Message For Invalid Commands OR No Data Available"""
    
    print(f"\n\nInvalid Command Error: User Entered An Invalid Command.")
    print(f"Please visit: https://edrewitz.github.io/WxData/METAR%20CLI for full detailed documentation.")
    
def _parse_proxy(value):
    if value is None:
        return None

    else:
        # Accept either http://host:port or https://host:port
        return {
            "http": value,
            "https": value,
        }
        
# ---------------------------------------------------------------------
# Top-level CLI group
# ---------------------------------------------------------------------
@_click.group(context_settings={"help_option_names": ["-h", "--help"]})
def madis_data():
    """MADIS Observational Data command line utilities."""
    pass

# ---------------------------------------------------------------------
# METAR CLI Commands
# ---------------------------------------------------------------------
@madis_data.group(name='fetch')
def madis():
    
    r"""
    
    ***NOAA MADIS API Command-Line Interface
    
    ***Single Station Time Series Commands ONLY***
    
    -sid - Station ID.
    
    ***Multi-Station Time Series Commands ONLY***
    
    -qt = Query Type. Default='state'. 
    
        The type of multistation query.
        
        ***Query Types***
            
        'state' or 'latlon'
        
    -st = State. Default='ca'. The 2-letter state identifier for when query_type='state'.
    
    -b = Bounding Box. Default=[0.0, 0.0, 90.0, 0.0].
    
        When `query_type='latlon'` this is where the bounding box is entered.
        
        `bounding_box=[southwest corner latitude, southwest corner longitude, northeast corner latitude, northeast corner longitude]`
        
    ***Universal Commands***
    
    -s = Start Time. Start Time in 'YYYY-mm-dd HH:MM' format
    
    -e = End Time. End Time in 'YYYY-mm-dd HH:MM' format
    
    -i = Interval. Default=5. 
            
            The time interval (i.e. 10 for every 10 minutes).
            
            This is specific to ASOS stations. For non-ASOS stations, this may need to be changed as 
            non-ASOS stations report in different intervals (i.e. 10 minute observations).
            
    -u = Interval Units. Default='minutes'. The units in time for the interval (minutes, hours or days).
    
    -v Variables to pass into the function. 
                  
        Default=['dew_point_temperature',
            'relative_humidity',
            'temperature',
            'wind_direction',
            'wind_speed',
            'altimeter']
                        
        ***Important***: Not every variable is available at every station.
                                            
        ***Variables***
        
        'dew point temperature'
        
        'dew point temperature - 15 minute observation'
        
        'dew point temperature - 1 hour average'
        
        'dew point temperature change - 1 hour'
        
        'relative humidity'
        
        'relative humidity - 15 minute observation'
        
        'relative humidity - 1 hour average'
        
        'relative humidity change - 1 hour'
        
        'water vapor mixing ratio'
        
        'water vapor mixing ratio - 15 minute observation'
        
        'water vapor mixing ratio change - 1 hour'
        
        'specific humidity'
        
        'specific humidity - 15 minute observation'
        
        'specific humidity - 1 hour average'
        
        'specific humidity change - 1 hour'
        
        'dew point depression'
        
        'dew point depression - 15 minute observation'
        
        'dew point depression - 1 hour average'
        
        'dew point depression change - 1 hour'
        
        'absolute humidity'
        
        'absolute humidity - 15 minute observation'
        
        'absolute humidity - 1 hour average'
        
        'absolute humidity change - 1 hour'
        
        'altimeter'
        
        'altimeter - 15 minute observation'
        
        'altimeter change - 1 hour'
        
        'pressure change - 3 hour'
        
        'character of pressure change - 3 hour'
        
        'sea level pressure'
        
        'station pressure'
        
        'station pressure - 15 minute observation'
        
        'temperature'
        
        'temperature - 15 minute observation'
        
        'temperature - 1 hour average'
        
        'temperature change - 1 hour'
        
        'virtual temperature'
        
        'virtual temperature - 15 minute observation'
        
        'virtual temperature - 1 hour average'
        
        'virtual temperature change - 1 hour'
        
        'wind direction'
        
        'wind direction - 15 minute average'
        
        'wind direction - 1 hour average'
        
        'wind direction - 24 hour average'
        
        'wind direction mean vector - 15 minute'
        
        'wind direction standard deviation - 15 minute'
        
        'mean unit vector wind direction - 15 minute'
        
        'wind speed'
        
        'wind speed - 15 minute observation'
        
        'wind speed - 1 hour average'
        
        'wind speed - 24 hour average'
        
        'wind speed standard deviation - 15 minute'
        
        'u-component of wind'
        
        'u-component of wind - 1 hour average'
        
        'u-component of wind - 24 hour average'
        
        'u-component of wind mean unit vector wind - 15 minute'
        
        'u-component of wind standard deviation - 15 minute'
        
        'v-component of wind'
        
        'v-component of wind - 1 hour average'
        
        'v-component of wind - 24 hour average'
        
        'v-component of wind mean unit vector wind - 15 minute'
        
        'v-component of wind standard deviation - 15 minute'
        
        'visibility'
        
        'vertical visibility'
        
        'wmo station number'
        
        'station elevation'
        
        'latitude'
        
        'longitude'
        
        'data platform type'
        
        'platform true direction'
        
        'platform true speed'
        
        'correction flag'
        
        'total precipitation'
        
        'accumulated precipitation - 5 minute'
        
        'accumulated precipitation - 15 minute'
        
        'accumulated precipitation - 1 hour'
        
        'accumulated precipitation - 1 hour ASOS start time'
        
        'accumulated precipitation - 3 hour'
        
        'accumulated precipitation - 6 hour'
        
        'accumulated precipitation - 12 hour'
        
        'accumulated precipitation - 18 hour'
        
        'accumulated precipitation - 24 hour'
        
        'accumulated precipitation - monthly'
        
        'accumulated precipitation - since local midnight'
        
        'accumulated precipitation - since utc midnight'
        
        'accumulated precipitation - yesterday local calendar day'
        
        'accumulated precipitation - user-defined day'
        
        'user-defined day start - HHMM'
        
        'precipitation rate'
        
        'precipitation intensity'
        
        'precipitation type'
        
        'sky cover layer base'
        
        'height of the lowest cloud layer'
        
        'low level cloud type'
        
        'middle level cloud type'
        
        'high level cloud type'
        
        'fraction of sky covered by clouds'
        
        'minimum temperature - 24 hour'
        
        'maximum temperature - 24 hour'
        
        'fuel moisture'
        
        'fuel temperature'
        
        'soil moisture tension'
        
        'soil moisture percent'
        
        'soil moisture percent - 2 inch'
        
        'soil moisture percent - 4 inch'
        
        'soil moisture percent - 8 inch'
        
        'soil moisture percent - 20 inch'
        
        'soil moisture percent - 40 inch'
        
        'soil temperature'
        
        'soil temperature - 2 inch'
        
        'soil temperature - 4 inch'
        
        'soil temperature - 8 inch'
        
        'soil temperature - 20 inch'
        
        'soil temperature - 40 inch'
        
        'wind direction at gust'
        
        'wind gust'
        
        'maximum wind direction'
        
        'wind direction at hourly maximum wind speed'
        
        'maximum wind speed'
        
        'maximum wind speed - 1 hour'
        
        'maximum wind speed - 24 hour'
        
        'direction of primary swell waves'
        
        'primary swell wave height'
        
        'primary swell wave period'
        
        'direction of secondary swell waves'
        
        'secondary swell wave height'
        
        'secondary swell wave period'
        
        'sea surface temperature'
        
        'tidal departure from predicted level'
        
        'tide indicator'
        
        'wave height'
        
        'wave period'
        
        'wave steepness'
        
        'wind wave period'
        
        'wind wave height'
        
        'high resolution wave height'
        
        'equivalent wind speed at 10m'
        
        'equivalent wind speed at 20m'
        
        'snow cover'
        
        'snowfall - 6 hour'
        
        'snowfall - 24 hour'
        
        'diffuse solar radiation - instantaneous'
        
        'diffuse solar radiation - 5 minute average'
        
        'diffuse solar radiation - 15 minute average'
        
        'diffuse solar radiation - 1 hour average'
        
        'diffuse solar radiation - 24 hour average'
        
        'direct solar radiation - instantaneous'
        
        'direct solar radiation - 5 minute average'
        
        'direct solar radiation - 15 minute average'
        
        'direct solar radiation - 1 hour average'
        
        'direct solar radiation - 24 hour average'
        
        'global solar radiation - instantaneous'
        
        'global solar radiation - 5 minute average'
        
        'global solar radiation - 15 minute average'
        
        'global solar radiation - 1 hour average'
        
        'global solar radiation - 24 hour average'
        
        'photosynthetically active radiation'
        
        'solar radiation - unknown type'
        
        'dew point from tenths of a degree celsius'
        
        'temperature from tenths of a degree celsius'
        
        'wet bulb temperature'
        
        'gpsmet precipitable water vapor'
        
        'gpsmet total signal delay'
        
        'gpsmet dry signal delay'
        
        'gpsmet wet signal delay'
        
        'gpsmet mean weighted temperature'
        
        'gpsmet formal error'
        
        'gpsmet wet delay mapping function'
        
        'road temperature - sensor 1'
        
        'road temperature - sensor 2'
        
        'road temperature - sensor 3'
        
        'road temperature - sensor 4'
        
        'road liquid freeze temperature - sensor 1'
        
        'road liquid freeze temperature - sensor 2'
        
        'road liquid freeze temperature - sensor 3'
        
        'road liquid freeze temperature - sensor 4'
        
        'road liquid chem factor - sensor 1'
        
        'road liquid chem factor - sensor 2'
        
        'road liquid chem factor - sensor 3'
        
        'road liquid chem factor - sensor 4'
        
        'road liquid chem percent - sensor 1'
        
        'road liquid chem percent - sensor 2'
        
        'road liquid chem percent - sensor 3'
        
        'road liquid chem percent - sensor 4'
        
        'road liquid ice percent - sensor 1'
        
        'road liquid ice percent - sensor 2'
        
        'road liquid ice percent - sensor 3'
        
        'road liquid ice percent - sensor 4'
        
        'road liquid depth - sensor 1'
        
        'road liquid depth - sensor 2'
        
        'road liquid depth - sensor 3'
        
        'road liquid depth - sensor 4'
        
        'road state - sensor 1'
        
        'road state - sensor 2'
        
        'road state - sensor 3'
        
        'road state - sensor 4'
        
        'road sub-surface temperature - sensor 1'
        
        'road sub-surface temperature - sensor 2'
        
        'road sub-surface temperature - sensor 3'
        
        'road sub-surface temperature - sensor 4'
        
        'battery voltage'
        
        'secondary battery voltage'
        
        'river stage'
        
        'station specific number 1'
        
        'station specific number 2'
        
        'commissioned status'
        
        'station quality indicator'
        
        'door open-closed indicator'
        
        'rim heating on-off indicator'
        
        'precipitation bucket level'
        
        'precipitation rim temperature'
        
        'vibrating wire depth - 1'
        
        'vibrating wire depth - 2'
        
        'vibrating wire depth - 3'
        
        'water elevation relative to mean lower low water'
        
        'number of observation - 15 minute'
        
        'average seconds between observations in 15 minute period'
        
        'number of sky cover observations'
        
        'automated station type'
        
        'report type'
        
        'present weather'
        
        'sky cover'
        
        'station location'
        
        'subprovider'
        
        'time of 24-hour minimum temperature'
        
        'time of 24-hour maximum temperature'
        
        'first observation time in 15 minute period'
        
        'last observation time in 15 minute period'
        
        'raw metar message'
        
        See https://edrewitz.github.io/WxData/GFS0P25%20CLI for available variables.
        
    -qc = Quality Control Level. Default='return observations passing all quality control checks'.
    
        This represents the level of quality control checks for an observation. The default is the highest level
        of QC checks.
    
        ***QC Check Levels***
        
        'return all observations regardless of quality control results'
        
        'return observations passing level 1'
        
        'return observations passing levels 1 and 2'
        
        'return observations passing levels 1 through 3'
        
        'return observations passing all quality control checks
        
    -p = Path. The parent directory for the MADIS data.
    
        Default [Single Station]='MADIS Data/Single Station Timeseries'. 
        
        Default [Multi Station]='MADIS Data/Multi Station Timeseries'. 
    
    -f = Filename. Default='default'. When set to 'default' the filename convention is as follows:
    
        ***For Single Station***

        `filename = {STATION_ID}-{START_TIME}-{END_TIME}.csv`
        
        Change 'default' to 'custom_file_name.csv' for manual file naming.
    
        ***For Multi-Station***
         If `query_type='state'` -> `filename = {STATE}-{START_TIME}-{END_TIME}.csv`
         
         If `query_type='latlon' -> `filename = bounding_box-{SW_LAT}-{SW_LON}-{NE_LAT}-{NE_LON}-{START_TIME}-{END_TIME}.csv`
        
        Change 'default' to 'custom_file_name.csv' for manual file naming. 
        
    -ct = Convert Temperature. (Default=True).
    
    When set to True any temperature fields are converted from Kelvin to either Celsius or Fahrenheit.
    
    -tu = Temperature Units. (Default=Fahrenheit).
    
    When -ct True this is where you declare the units for temperature to be converted to. 
    
    -m = Download Method. Default='chunk'. 
    
        There are two methods to download the MADIS data:
    
        1) chunk
        
        2) individual
        
        `download_method='individual'` - Downloads each observation individually. 
        
        `interval` matters when `download_method='individual'`. 
        
        This is recommended when you are downloading a small amount of data.
        
        `download_method='chunk'` - Downloads the data in sets of chunks that are 119 minutes each and then
        a final chunk with the remainder of minutes. The maximum temporal length of an individual download from
        NOAA's MADIS data server is 119 minutes. When downloading large amounts of data it is highly recommended
        to set `download_method='chunk'` in order to speed up the download.
        
    --proxy = Proxy Server (Default=None).
    
    Client assumes user is not trying to download data through a proxy server.
    
    If you are using a proxy server you can define it by using --proxy https://proxy-server-address:proxy-server-port
    
    """
@madis.command("single")
@_click.option(
    "--station_id",
    "-sid",
    type=str,
    help="Station Identifier"
)

@_click.option(
    "--start_time",
    "-s",
    type=str,
    help="Start Time in 'YYYY-mm-dd HH:MM' format"
)

@_click.option(
    "--end_time",
    "-e",
    type=str,
    help="End Time in 'YYYY-mm-dd HH:MM' format"
)

@_click.option(
    "--interval",
    "-i",
    default=5,
    show_default=True,
    type=int,
    help=("""
        Default=5. 
        
        The time interval (i.e. 10 for every 10 minutes).
        
        
        This is specific to ASOS stations. For non-ASOS stations, this may need to be changed as 
        non-ASOS stations report in different intervals (i.e. 10 minute observations).""")
)

@_click.option(
    "--interval_units",
    "-u",
    default='minutes',
    show_default=True,
    type=str,
    help=("""Default='minutes'. The units in time for the interval (minutes, hours or days).""")
)

@_click.option('--variables', 
              '-v', 
              default=['dew_point_temperature',
                        'relative_humidity',
                        'temperature',
                        'wind_direction',
                        'wind_speed',
                        'altimeter'],
              multiple=True, 
              show_default=True,
              type=str,
              help=(
                  """Variables to pass into the function. 
                  
                  Default=['dew_point_temperature',
                        'relative_humidity',
                        'temperature',
                        'wind_direction',
                        'wind_speed',
                        'altimeter']
                        
                    ***Important***: Not every variable is available at every station.
                                                        
                    ***Variables***
                    
                    'dew point temperature'
                    
                    'dew point temperature - 15 minute observation'
                    
                    'dew point temperature - 1 hour average'
                    
                    'dew point temperature change - 1 hour'
                    
                    'relative humidity'
                    
                    'relative humidity - 15 minute observation'
                    
                    'relative humidity - 1 hour average'
                    
                    'relative humidity change - 1 hour'
                    
                    'water vapor mixing ratio'
                    
                    'water vapor mixing ratio - 15 minute observation'
                    
                    'water vapor mixing ratio change - 1 hour'
                    
                    'specific humidity'
                    
                    'specific humidity - 15 minute observation'
                    
                    'specific humidity - 1 hour average'
                    
                    'specific humidity change - 1 hour'
                    
                    'dew point depression'
                    
                    'dew point depression - 15 minute observation'
                    
                    'dew point depression - 1 hour average'
                    
                    'dew point depression change - 1 hour'
                    
                    'absolute humidity'
                    
                    'absolute humidity - 15 minute observation'
                    
                    'absolute humidity - 1 hour average'
                    
                    'absolute humidity change - 1 hour'
                    
                    'altimeter'
                    
                    'altimeter - 15 minute observation'
                    
                    'altimeter change - 1 hour'
                    
                    'pressure change - 3 hour'
                    
                    'character of pressure change - 3 hour'
                    
                    'sea level pressure'
                    
                    'station pressure'
                    
                    'station pressure - 15 minute observation'
                    
                    'temperature'
                    
                    'temperature - 15 minute observation'
                    
                    'temperature - 1 hour average'
                    
                    'temperature change - 1 hour'
                    
                    'virtual temperature'
                    
                    'virtual temperature - 15 minute observation'
                    
                    'virtual temperature - 1 hour average'
                    
                    'virtual temperature change - 1 hour'
                    
                    'wind direction'
                    
                    'wind direction - 15 minute average'
                    
                    'wind direction - 1 hour average'
                    
                    'wind direction - 24 hour average'
                    
                    'wind direction mean vector - 15 minute'
                    
                    'wind direction standard deviation - 15 minute'
                    
                    'mean unit vector wind direction - 15 minute'
                    
                    'wind speed'
                    
                    'wind speed - 15 minute observation'
                    
                    'wind speed - 1 hour average'
                    
                    'wind speed - 24 hour average'
                    
                    'wind speed standard deviation - 15 minute'
                    
                    'u-component of wind'
                    
                    'u-component of wind - 1 hour average'
                    
                    'u-component of wind - 24 hour average'
                    
                    'u-component of wind mean unit vector wind - 15 minute'
                    
                    'u-component of wind standard deviation - 15 minute'
                    
                    'v-component of wind'
                    
                    'v-component of wind - 1 hour average'
                    
                    'v-component of wind - 24 hour average'
                    
                    'v-component of wind mean unit vector wind - 15 minute'
                    
                    'v-component of wind standard deviation - 15 minute'
                    
                    'visibility'
                    
                    'vertical visibility'
                    
                    'wmo station number'
                    
                    'station elevation'
                    
                    'latitude'
                    
                    'longitude'
                    
                    'data platform type'
                    
                    'platform true direction'
                    
                    'platform true speed'
                    
                    'correction flag'
                    
                    'total precipitation'
                    
                    'accumulated precipitation - 5 minute'
                    
                    'accumulated precipitation - 15 minute'
                    
                    'accumulated precipitation - 1 hour'
                    
                    'accumulated precipitation - 1 hour ASOS start time'
                    
                    'accumulated precipitation - 3 hour'
                    
                    'accumulated precipitation - 6 hour'
                    
                    'accumulated precipitation - 12 hour'
                    
                    'accumulated precipitation - 18 hour'
                    
                    'accumulated precipitation - 24 hour'
                    
                    'accumulated precipitation - monthly'
                    
                    'accumulated precipitation - since local midnight'
                    
                    'accumulated precipitation - since utc midnight'
                    
                    'accumulated precipitation - yesterday local calendar day'
                    
                    'accumulated precipitation - user-defined day'
                    
                    'user-defined day start - HHMM'
                    
                    'precipitation rate'
                    
                    'precipitation intensity'
                    
                    'precipitation type'
                    
                    'sky cover layer base'
                    
                    'height of the lowest cloud layer'
                    
                    'low level cloud type'
                    
                    'middle level cloud type'
                    
                    'high level cloud type'
                    
                    'fraction of sky covered by clouds'
                    
                    'minimum temperature - 24 hour'
                    
                    'maximum temperature - 24 hour'
                    
                    'fuel moisture'
                    
                    'fuel temperature'
                    
                    'soil moisture tension'
                    
                    'soil moisture percent'
                    
                    'soil moisture percent - 2 inch'
                    
                    'soil moisture percent - 4 inch'
                    
                    'soil moisture percent - 8 inch'
                    
                    'soil moisture percent - 20 inch'
                    
                    'soil moisture percent - 40 inch'
                    
                    'soil temperature'
                    
                    'soil temperature - 2 inch'
                    
                    'soil temperature - 4 inch'
                    
                    'soil temperature - 8 inch'
                    
                    'soil temperature - 20 inch'
                    
                    'soil temperature - 40 inch'
                    
                    'wind direction at gust'
                    
                    'wind gust'
                    
                    'maximum wind direction'
                    
                    'wind direction at hourly maximum wind speed'
                    
                    'maximum wind speed'
                    
                    'maximum wind speed - 1 hour'
                    
                    'maximum wind speed - 24 hour'
                    
                    'direction of primary swell waves'
                    
                    'primary swell wave height'
                    
                    'primary swell wave period'
                    
                    'direction of secondary swell waves'
                    
                    'secondary swell wave height'
                    
                    'secondary swell wave period'
                    
                    'sea surface temperature'
                    
                    'tidal departure from predicted level'
                    
                    'tide indicator'
                    
                    'wave height'
                    
                    'wave period'
                    
                    'wave steepness'
                    
                    'wind wave period'
                    
                    'wind wave height'
                    
                    'high resolution wave height'
                    
                    'equivalent wind speed at 10m'
                    
                    'equivalent wind speed at 20m'
                    
                    'snow cover'
                    
                    'snowfall - 6 hour'
                    
                    'snowfall - 24 hour'
                    
                    'diffuse solar radiation - instantaneous'
                    
                    'diffuse solar radiation - 5 minute average'
                    
                    'diffuse solar radiation - 15 minute average'
                    
                    'diffuse solar radiation - 1 hour average'
                    
                    'diffuse solar radiation - 24 hour average'
                    
                    'direct solar radiation - instantaneous'
                    
                    'direct solar radiation - 5 minute average'
                    
                    'direct solar radiation - 15 minute average'
                    
                    'direct solar radiation - 1 hour average'
                    
                    'direct solar radiation - 24 hour average'
                    
                    'global solar radiation - instantaneous'
                    
                    'global solar radiation - 5 minute average'
                    
                    'global solar radiation - 15 minute average'
                    
                    'global solar radiation - 1 hour average'
                    
                    'global solar radiation - 24 hour average'
                    
                    'photosynthetically active radiation'
                    
                    'solar radiation - unknown type'
                    
                    'dew point from tenths of a degree celsius'
                    
                    'temperature from tenths of a degree celsius'
                    
                    'wet bulb temperature'
                    
                    'gpsmet precipitable water vapor'
                    
                    'gpsmet total signal delay'
                    
                    'gpsmet dry signal delay'
                    
                    'gpsmet wet signal delay'
                    
                    'gpsmet mean weighted temperature'
                    
                    'gpsmet formal error'
                    
                    'gpsmet wet delay mapping function'
                    
                    'road temperature - sensor 1'
                    
                    'road temperature - sensor 2'
                    
                    'road temperature - sensor 3'
                    
                    'road temperature - sensor 4'
                    
                    'road liquid freeze temperature - sensor 1'
                    
                    'road liquid freeze temperature - sensor 2'
                    
                    'road liquid freeze temperature - sensor 3'
                    
                    'road liquid freeze temperature - sensor 4'
                    
                    'road liquid chem factor - sensor 1'
                    
                    'road liquid chem factor - sensor 2'
                    
                    'road liquid chem factor - sensor 3'
                    
                    'road liquid chem factor - sensor 4'
                    
                    'road liquid chem percent - sensor 1'
                    
                    'road liquid chem percent - sensor 2'
                    
                    'road liquid chem percent - sensor 3'
                    
                    'road liquid chem percent - sensor 4'
                    
                    'road liquid ice percent - sensor 1'
                    
                    'road liquid ice percent - sensor 2'
                    
                    'road liquid ice percent - sensor 3'
                    
                    'road liquid ice percent - sensor 4'
                    
                    'road liquid depth - sensor 1'
                    
                    'road liquid depth - sensor 2'
                    
                    'road liquid depth - sensor 3'
                    
                    'road liquid depth - sensor 4'
                    
                    'road state - sensor 1'
                    
                    'road state - sensor 2'
                    
                    'road state - sensor 3'
                    
                    'road state - sensor 4'
                    
                    'road sub-surface temperature - sensor 1'
                    
                    'road sub-surface temperature - sensor 2'
                    
                    'road sub-surface temperature - sensor 3'
                    
                    'road sub-surface temperature - sensor 4'
                    
                    'battery voltage'
                    
                    'secondary battery voltage'
                    
                    'river stage'
                    
                    'station specific number 1'
                    
                    'station specific number 2'
                    
                    'commissioned status'
                    
                    'station quality indicator'
                    
                    'door open-closed indicator'
                    
                    'rim heating on-off indicator'
                    
                    'precipitation bucket level'
                    
                    'precipitation rim temperature'
                    
                    'vibrating wire depth - 1'
                    
                    'vibrating wire depth - 2'
                    
                    'vibrating wire depth - 3'
                    
                    'water elevation relative to mean lower low water'
                    
                    'number of observation - 15 minute'
                    
                    'average seconds between observations in 15 minute period'
                    
                    'number of sky cover observations'
                    
                    'automated station type'
                    
                    'report type'
                    
                    'present weather'
                    
                    'sky cover'
                    
                    'station location'
                    
                    'subprovider'
                    
                    'time of 24-hour minimum temperature'
                    
                    'time of 24-hour maximum temperature'
                    
                    'first observation time in 15 minute period'
                    
                    'last observation time in 15 minute period'
                    
                    'raw metar message'
                  
                  See https://edrewitz.github.io/WxData/GFS0P25%20CLI for available variables."""
                  
                  )
)

@_click.option(
    "--qc_level",
    "-qc",
    default='return observations passing all quality control checks',
    show_default=True,
    type=str,
    help=("""Default='return observations passing all quality control checks'.
    
        This represents the level of quality control checks for an observation. The default is the highest level
        of QC checks.
    
        ***QC Check Levels***
        
        'return all observations regardless of quality control results'
        
        'return observations passing level 1'
        
        'return observations passing levels 1 and 2'
        
        'return observations passing levels 1 through 3'
        
        'return observations passing all quality control checks'""")
)

@_click.option(
    "--path",
    "-p",
    default='MADIS Data/Single Station Timeseries',
    show_default=True,
    type=str,
    help="Default='MADIS Data/Single Station Timeseries'. The parent directory for the MADIS data."
)

@_click.option(
    "--filename",
    "-f",
    default='default',
    type=str,
    help=("""Default='default'. When set to 'default' the filename convention is as follows:
    
        `filename = {STATION_ID}-{START_TIME}-{END_TIME}.csv`
        
        Change 'default' to 'custom_file_name.csv' for manual file naming.""")
)

@_click.option(
    "--convert_temperature",
    "-ct",
    default=True,
    show_default=True,
    type=bool,
    help="When set to True any temperature fields are converted from Kelvin to either Celsius or Fahrenheit."
)

@_click.option(
    "--convert_to",
    "-tu",
    default='fahrenheit',
    show_default=True,
    type=str,
    help="When -ct True this is where you declare the units for temperature to be converted to."
)

@_click.option(
    "--method",
    "-m",
    default='chunk',
    show_default=True,
    type=str,
    help=("""Default='chunk'. 
    
        There are two methods to download the MADIS data:
    
        1) chunk
        
        2) individual
        
        `download_method='individual'` - Downloads each observation individually. 
        
        `interval` matters when `download_method='individual'`. 
        
        This is recommended when you are downloading a small amount of data.
        
        `download_method='chunk'` - Downloads the data in sets of chunks that are 119 minutes each and then
        a final chunk with the remainder of minutes. The maximum temporal length of an individual download from
        NOAA's MADIS data server is 119 minutes. When downloading large amounts of data it is highly recommended
        to set `download_method='chunk'` in order to speed up the download. """)
)

@_click.option(
    "--proxy",
    default=None,
    callback=lambda _, __, v: _parse_proxy(v),
    show_default=True,
    help="Proxy URL (e.g., https://proxy-server-address:proxy-server-port). Default: no proxy.",
)

def single_time_series(station_id,
                       start_time,
                       end_time,
                       interval,
                       interval_units,
                       variables,
                       qc_level,
                       path,
                       filename,
                       convert_temperature,
                       convert_to,
                       method,
                       proxy):
    
    """Downloads Single Station Timeseries from NOAA MADIS API"""
    
    try:
        vars_fixed = []
        for v in variables:
            v = v.replace('_', ' ')
            vars_fixed.append(v)
            
        if current_os == "Windows":
            path = path.replace('/', '\\')
        else:
            pass
        
        qc_level = qc_level.replace('_', ' ')
    
        convert_to = convert_to.lower()
        
        _fetch_madis_single(station_id,
                            start_time,
                            end_time,
                            interval=interval,
                            interval_units=interval_units,
                            variables=vars_fixed,
                            qc_level=qc_level,
                            path=path,
                            filename=filename,
                            convert_temperature=convert_temperature,
                            convert_to=convert_to,
                            download_method=method,
                            proxies=proxy,
                            return_pandas_df=False,
                            to_csv=True,
                            notifications='on')
    except Exception as e:
        _command_error_message()
        print("System Exit")
        _sys.exit(1)
        
@madis.command("multi")
@_click.option(
    "--start_time",
    "-s",
    type=str,
    help="Start Time in 'YYYY-mm-dd HH:MM' format"
)

@_click.option(
    "--end_time",
    "-e",
    type=str,
    help="End Time in 'YYYY-mm-dd HH:MM' format"
)

@_click.option(
    "--interval",
    "-i",
    default=5,
    show_default=True,
    type=int,
    help=("""
        Default=5. 
        
        The time interval (i.e. 10 for every 10 minutes).
        
        
        This is specific to ASOS stations. For non-ASOS stations, this may need to be changed as 
        non-ASOS stations report in different intervals (i.e. 10 minute observations).""")
)

@_click.option(
    "--interval_units",
    "-u",
    default='minutes',
    show_default=True,
    type=str,
    help=("""Default='minutes'. The units in time for the interval (minutes, hours or days).""")
)

@_click.option('--variables', 
              '-v', 
              default=['dew_point_temperature',
                        'relative_humidity',
                        'temperature',
                        'wind_direction',
                        'wind_speed',
                        'altimeter'],
              multiple=True, 
              show_default=True,
              type=str,
              help=(
                  """Variables to pass into the function. 
                  
                  Default=['dew_point_temperature',
                        'relative_humidity',
                        'temperature',
                        'wind_direction',
                        'wind_speed',
                        'altimeter']
                        
                    ***Important***: Not every variable is available at every station.
                                                        
                    ***Variables***
                    
                    'dew point temperature'
                    
                    'dew point temperature - 15 minute observation'
                    
                    'dew point temperature - 1 hour average'
                    
                    'dew point temperature change - 1 hour'
                    
                    'relative humidity'
                    
                    'relative humidity - 15 minute observation'
                    
                    'relative humidity - 1 hour average'
                    
                    'relative humidity change - 1 hour'
                    
                    'water vapor mixing ratio'
                    
                    'water vapor mixing ratio - 15 minute observation'
                    
                    'water vapor mixing ratio change - 1 hour'
                    
                    'specific humidity'
                    
                    'specific humidity - 15 minute observation'
                    
                    'specific humidity - 1 hour average'
                    
                    'specific humidity change - 1 hour'
                    
                    'dew point depression'
                    
                    'dew point depression - 15 minute observation'
                    
                    'dew point depression - 1 hour average'
                    
                    'dew point depression change - 1 hour'
                    
                    'absolute humidity'
                    
                    'absolute humidity - 15 minute observation'
                    
                    'absolute humidity - 1 hour average'
                    
                    'absolute humidity change - 1 hour'
                    
                    'altimeter'
                    
                    'altimeter - 15 minute observation'
                    
                    'altimeter change - 1 hour'
                    
                    'pressure change - 3 hour'
                    
                    'character of pressure change - 3 hour'
                    
                    'sea level pressure'
                    
                    'station pressure'
                    
                    'station pressure - 15 minute observation'
                    
                    'temperature'
                    
                    'temperature - 15 minute observation'
                    
                    'temperature - 1 hour average'
                    
                    'temperature change - 1 hour'
                    
                    'virtual temperature'
                    
                    'virtual temperature - 15 minute observation'
                    
                    'virtual temperature - 1 hour average'
                    
                    'virtual temperature change - 1 hour'
                    
                    'wind direction'
                    
                    'wind direction - 15 minute average'
                    
                    'wind direction - 1 hour average'
                    
                    'wind direction - 24 hour average'
                    
                    'wind direction mean vector - 15 minute'
                    
                    'wind direction standard deviation - 15 minute'
                    
                    'mean unit vector wind direction - 15 minute'
                    
                    'wind speed'
                    
                    'wind speed - 15 minute observation'
                    
                    'wind speed - 1 hour average'
                    
                    'wind speed - 24 hour average'
                    
                    'wind speed standard deviation - 15 minute'
                    
                    'u-component of wind'
                    
                    'u-component of wind - 1 hour average'
                    
                    'u-component of wind - 24 hour average'
                    
                    'u-component of wind mean unit vector wind - 15 minute'
                    
                    'u-component of wind standard deviation - 15 minute'
                    
                    'v-component of wind'
                    
                    'v-component of wind - 1 hour average'
                    
                    'v-component of wind - 24 hour average'
                    
                    'v-component of wind mean unit vector wind - 15 minute'
                    
                    'v-component of wind standard deviation - 15 minute'
                    
                    'visibility'
                    
                    'vertical visibility'
                    
                    'wmo station number'
                    
                    'station elevation'
                    
                    'latitude'
                    
                    'longitude'
                    
                    'data platform type'
                    
                    'platform true direction'
                    
                    'platform true speed'
                    
                    'correction flag'
                    
                    'total precipitation'
                    
                    'accumulated precipitation - 5 minute'
                    
                    'accumulated precipitation - 15 minute'
                    
                    'accumulated precipitation - 1 hour'
                    
                    'accumulated precipitation - 1 hour ASOS start time'
                    
                    'accumulated precipitation - 3 hour'
                    
                    'accumulated precipitation - 6 hour'
                    
                    'accumulated precipitation - 12 hour'
                    
                    'accumulated precipitation - 18 hour'
                    
                    'accumulated precipitation - 24 hour'
                    
                    'accumulated precipitation - monthly'
                    
                    'accumulated precipitation - since local midnight'
                    
                    'accumulated precipitation - since utc midnight'
                    
                    'accumulated precipitation - yesterday local calendar day'
                    
                    'accumulated precipitation - user-defined day'
                    
                    'user-defined day start - HHMM'
                    
                    'precipitation rate'
                    
                    'precipitation intensity'
                    
                    'precipitation type'
                    
                    'sky cover layer base'
                    
                    'height of the lowest cloud layer'
                    
                    'low level cloud type'
                    
                    'middle level cloud type'
                    
                    'high level cloud type'
                    
                    'fraction of sky covered by clouds'
                    
                    'minimum temperature - 24 hour'
                    
                    'maximum temperature - 24 hour'
                    
                    'fuel moisture'
                    
                    'fuel temperature'
                    
                    'soil moisture tension'
                    
                    'soil moisture percent'
                    
                    'soil moisture percent - 2 inch'
                    
                    'soil moisture percent - 4 inch'
                    
                    'soil moisture percent - 8 inch'
                    
                    'soil moisture percent - 20 inch'
                    
                    'soil moisture percent - 40 inch'
                    
                    'soil temperature'
                    
                    'soil temperature - 2 inch'
                    
                    'soil temperature - 4 inch'
                    
                    'soil temperature - 8 inch'
                    
                    'soil temperature - 20 inch'
                    
                    'soil temperature - 40 inch'
                    
                    'wind direction at gust'
                    
                    'wind gust'
                    
                    'maximum wind direction'
                    
                    'wind direction at hourly maximum wind speed'
                    
                    'maximum wind speed'
                    
                    'maximum wind speed - 1 hour'
                    
                    'maximum wind speed - 24 hour'
                    
                    'direction of primary swell waves'
                    
                    'primary swell wave height'
                    
                    'primary swell wave period'
                    
                    'direction of secondary swell waves'
                    
                    'secondary swell wave height'
                    
                    'secondary swell wave period'
                    
                    'sea surface temperature'
                    
                    'tidal departure from predicted level'
                    
                    'tide indicator'
                    
                    'wave height'
                    
                    'wave period'
                    
                    'wave steepness'
                    
                    'wind wave period'
                    
                    'wind wave height'
                    
                    'high resolution wave height'
                    
                    'equivalent wind speed at 10m'
                    
                    'equivalent wind speed at 20m'
                    
                    'snow cover'
                    
                    'snowfall - 6 hour'
                    
                    'snowfall - 24 hour'
                    
                    'diffuse solar radiation - instantaneous'
                    
                    'diffuse solar radiation - 5 minute average'
                    
                    'diffuse solar radiation - 15 minute average'
                    
                    'diffuse solar radiation - 1 hour average'
                    
                    'diffuse solar radiation - 24 hour average'
                    
                    'direct solar radiation - instantaneous'
                    
                    'direct solar radiation - 5 minute average'
                    
                    'direct solar radiation - 15 minute average'
                    
                    'direct solar radiation - 1 hour average'
                    
                    'direct solar radiation - 24 hour average'
                    
                    'global solar radiation - instantaneous'
                    
                    'global solar radiation - 5 minute average'
                    
                    'global solar radiation - 15 minute average'
                    
                    'global solar radiation - 1 hour average'
                    
                    'global solar radiation - 24 hour average'
                    
                    'photosynthetically active radiation'
                    
                    'solar radiation - unknown type'
                    
                    'dew point from tenths of a degree celsius'
                    
                    'temperature from tenths of a degree celsius'
                    
                    'wet bulb temperature'
                    
                    'gpsmet precipitable water vapor'
                    
                    'gpsmet total signal delay'
                    
                    'gpsmet dry signal delay'
                    
                    'gpsmet wet signal delay'
                    
                    'gpsmet mean weighted temperature'
                    
                    'gpsmet formal error'
                    
                    'gpsmet wet delay mapping function'
                    
                    'road temperature - sensor 1'
                    
                    'road temperature - sensor 2'
                    
                    'road temperature - sensor 3'
                    
                    'road temperature - sensor 4'
                    
                    'road liquid freeze temperature - sensor 1'
                    
                    'road liquid freeze temperature - sensor 2'
                    
                    'road liquid freeze temperature - sensor 3'
                    
                    'road liquid freeze temperature - sensor 4'
                    
                    'road liquid chem factor - sensor 1'
                    
                    'road liquid chem factor - sensor 2'
                    
                    'road liquid chem factor - sensor 3'
                    
                    'road liquid chem factor - sensor 4'
                    
                    'road liquid chem percent - sensor 1'
                    
                    'road liquid chem percent - sensor 2'
                    
                    'road liquid chem percent - sensor 3'
                    
                    'road liquid chem percent - sensor 4'
                    
                    'road liquid ice percent - sensor 1'
                    
                    'road liquid ice percent - sensor 2'
                    
                    'road liquid ice percent - sensor 3'
                    
                    'road liquid ice percent - sensor 4'
                    
                    'road liquid depth - sensor 1'
                    
                    'road liquid depth - sensor 2'
                    
                    'road liquid depth - sensor 3'
                    
                    'road liquid depth - sensor 4'
                    
                    'road state - sensor 1'
                    
                    'road state - sensor 2'
                    
                    'road state - sensor 3'
                    
                    'road state - sensor 4'
                    
                    'road sub-surface temperature - sensor 1'
                    
                    'road sub-surface temperature - sensor 2'
                    
                    'road sub-surface temperature - sensor 3'
                    
                    'road sub-surface temperature - sensor 4'
                    
                    'battery voltage'
                    
                    'secondary battery voltage'
                    
                    'river stage'
                    
                    'station specific number 1'
                    
                    'station specific number 2'
                    
                    'commissioned status'
                    
                    'station quality indicator'
                    
                    'door open-closed indicator'
                    
                    'rim heating on-off indicator'
                    
                    'precipitation bucket level'
                    
                    'precipitation rim temperature'
                    
                    'vibrating wire depth - 1'
                    
                    'vibrating wire depth - 2'
                    
                    'vibrating wire depth - 3'
                    
                    'water elevation relative to mean lower low water'
                    
                    'number of observation - 15 minute'
                    
                    'average seconds between observations in 15 minute period'
                    
                    'number of sky cover observations'
                    
                    'automated station type'
                    
                    'report type'
                    
                    'present weather'
                    
                    'sky cover'
                    
                    'station location'
                    
                    'subprovider'
                    
                    'time of 24-hour minimum temperature'
                    
                    'time of 24-hour maximum temperature'
                    
                    'first observation time in 15 minute period'
                    
                    'last observation time in 15 minute period'
                    
                    'raw metar message'
                  
                  See https://edrewitz.github.io/WxData/GFS0P25%20CLI for available variables."""
                  
                  )
)

@_click.option(
    "--qc_level",
    "-qc",
    default='return observations passing all quality control checks',
    show_default=True,
    type=str,
    help=("""Default='return observations passing all quality control checks'.
    
        This represents the level of quality control checks for an observation. The default is the highest level
        of QC checks.
    
        ***QC Check Levels***
        
        'return all observations regardless of quality control results'
        
        'return observations passing level 1'
        
        'return observations passing levels 1 and 2'
        
        'return observations passing levels 1 through 3'
        
        'return observations passing all quality control checks'""")
)

@_click.option(
    "--path",
    "-p",
    default='MADIS Data/Multi Station Timeseries',
    show_default=True,
    type=str,
    help="Default='MADIS Data/Multi Station Timeseries'. The parent directory for the MADIS data."
)

@_click.option(
    "--filename",
    "-f",
    default='default',
    type=str,
    help=("""Default='default'. When set to 'default' the filename convention is as follows:
    
         If `query_type='state'` -> `filename = {STATE}-{START_TIME}-{END_TIME}.csv`
         If `query_type='latlon' -> `filename = bounding_box-{SW_LAT}-{SW_LON}-{NE_LAT}-{NE_LON}-{START_TIME}-{END_TIME}.csv`
        
        Change 'default' to 'custom_file_name.csv' for manual file naming. 
        
        """)
)

@_click.option(
    "--convert_temperature",
    "-ct",
    default=True,
    show_default=True,
    type=bool,
    help="When set to True any temperature fields are converted from Kelvin to either Celsius or Fahrenheit."
)

@_click.option(
    "--convert_to",
    "-tu",
    default='fahrenheit',
    show_default=True,
    type=str,
    help="When -ct True this is where you declare the units for temperature to be converted to."
)

@_click.option(
    "--method",
    "-m",
    default='chunk',
    show_default=True,
    type=str,
    help=("""Default='chunk'. 
    
        There are two methods to download the MADIS data:
    
        1) chunk
        
        2) individual
        
        `download_method='individual'` - Downloads each observation individually. 
        
        `interval` matters when `download_method='individual'`. 
        
        This is recommended when you are downloading a small amount of data.
        
        `download_method='chunk'` - Downloads the data in sets of chunks that are 119 minutes each and then
        a final chunk with the remainder of minutes. The maximum temporal length of an individual download from
        NOAA's MADIS data server is 119 minutes. When downloading large amounts of data it is highly recommended
        to set `download_method='chunk'` in order to speed up the download. """)
)

@_click.option(
    "--query_type",
    "-qt",
    default='state',
    show_default=True,
    type=str,
    help=("""Default='state'. The type of multistation query.
    
        ***Query Types***
        
        'state' or 'latlon'
        
        """)
)

@_click.option(
    "--state",
    "-st",
    default='ca',
    show_default=True,
    type=str,
    help=("""Default='ca'. The 2-letter state identifier for when query_type='state'.""")
)

@_click.option(
    "--bounding_box",
    "-b",
    default=[0.0, 0.0, 90.0, 0.0],
    multiple=True,
    show_default=True,
    type=float,
    help=("""Default=[0.0, 0.0, 90.0, 0.0].
    
        When `query_type='latlon'` this is where the bounding box is entered.
        
        `bounding_box=[southwest corner latitude, southwest corner longitude, northeast corner latitude, northeast corner longitude]`
        
        """)
)

@_click.option(
    "--proxy",
    default=None,
    callback=lambda _, __, v: _parse_proxy(v),
    show_default=True,
    help="Proxy URL (e.g., https://proxy-server-address:proxy-server-port). Default: no proxy.",
)

def multi_time_series(start_time,
                      end_time,
                      interval,
                      interval_units,
                      variables,
                      qc_level,
                      path,
                      filename,
                      convert_temperature,
                      convert_to,
                      method,
                      query_type,
                      state,
                      bounding_box,
                      proxy):
    
    """Downloads Multi-Station Timeseries from NOAA MADIS API"""
    
    try:
        vars_fixed = []
        for v in variables:
            v = v.replace('_', ' ')
            vars_fixed.append(v)
            
        if current_os == "Windows":
            path = path.replace('/', '\\')
        else:
            pass
        
        qc_level = qc_level.replace('_', ' ')
    
        convert_to = convert_to.lower()
        
        _fetch_madis_multiple(start_time,
                              end_time,
                              interval=interval,
                              interval_units=interval_units,
                              variables=vars_fixed,
                              qc_level=qc_level,
                              path=path,
                              filename=filename,
                              convert_temperature=convert_temperature,
                              convert_to=convert_to,
                              download_method=method,
                              query_type=query_type,
                              state=state,
                              bounding_box=bounding_box,
                              proxies=proxy,
                              return_pandas_df=False,
                              to_csv=True,
                              notifications='on')
        
    except Exception as e:
        _command_error_message()
        print("System Exit")
        _sys.exit(1)
        
# ---------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------
def main():
    madis_data()
    
if __name__ == "__main__":
    main()