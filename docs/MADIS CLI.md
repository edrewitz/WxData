---
title: MADIS CLI
---

# MADIS Command Line Interface

***Single Station Time Series Commands ONLY***

**-sid** - Station ID.

***Multi-Station Time Series Commands ONLY***

**-qt** = Query Type. Default='state'. 

  The type of multistation query.
  
  *Query Types*
      
  'state' or 'latlon'
  
**-st** = State. Default='ca'. The 2-letter state identifier for when query_type='state'.

**-b** = Bounding Box. `Default=[0.0, 0.0, 90.0, 0.0]`.

  When `query_type='latlon'` this is where the bounding box is entered.
    
`bounding_box=[southwest corner latitude, southwest corner longitude, northeast corner latitude, northeast corner longitude]`
    
***Universal Commands***

**-s** = Start Time. Start Time in `YYYY-mm-dd_HH:MM` format

**-e** = End Time. End Time in `YYYY-mm-dd_HH:MM` format

**-i** = Interval. Default=5. 
        
  The time interval (i.e. 10 for every 10 minutes).
  
  This is specific to ASOS stations. For non-ASOS stations, this may need to be changed as 
  non-ASOS stations report in different intervals (i.e. 10 minute observations).
        
**-u** = Interval Units. Default='minutes'. The units in time for the interval (minutes, hours or days).

**-v** Variables to pass into the function. 
              
  Default=['dew_point_temperature',
      'relative_humidity',
      'temperature',
      'wind_direction',
      'wind_speed',
      'altimeter']
                    
  ***Important***: Not every variable is available at every station.
                                      
  ***Variables***

  ```python
  'dew_point_temperature'

  'dew_point_temperature_-_15_minute_observation'

  'dew_point_temperature_-_1_hour_average'

  'dew_point_temperature_change_-_1_hour'

  'relative_humidity'

  'relative_humidity_-_15_minute_observation'

  'relative_humidity_-_1_hour_average'

  'relative_humidity_change_-_1_hour'

  'water_vapor_mixing_ratio'

  'water_vapor_mixing_ratio_-_15_minute_observation'

  'water_vapor_mixing_ratio_change_-_1_hour'

  'specific_humidity'

  'specific_humidity_-_15_minute_observation'

  'specific_humidity_-_1_hour_average'

  'specific_humidity_change_-_1_hour'

  'dew_point_depression'

  'dew_point_depression_-_15_minute_observation'

  'dew_point_depression_-_1_hour_average'

  'dew_point_depression_change_-_1_hour'

  'absolute_humidity'

  'absolute_humidity_-_15_minute_observation'

  'absolute_humidity_-_1_hour_average'

  'absolute_humidity_change_-_1_hour'

  'altimeter'

  'altimeter_-_15_minute_observation'

  'altimeter_change_-_1_hour'

  'pressure_change_-_3_hour'

  'character_of_pressure_change_-_3_hour'

  'sea_level_pressure'

  'station_pressure'

  'station_pressure_-_15_minute_observation'

  'temperature'

  'temperature_-_15_minute_observation'

  'temperature_-_1_hour_average'

  'temperature_change_-_1_hour'

  'virtual_temperature'

  'virtual_temperature_-_15_minute_observation'

  'virtual_temperature_-_1_hour_average'

  'virtual_temperature_change_-_1_hour'

  'wind_direction'

  'wind_direction_-_15_minute_average'

  'wind_direction_-_1_hour_average'

  'wind_direction_-_24_hour_average'

  'wind_direction_mean_vector_-_15_minute'

  'wind_direction_standard_deviation_-_15_minute'

  'mean_unit_vector_wind_direction_-_15_minute'

  'wind_speed'

  'wind_speed_-_15_minute_observation'

  'wind_speed_-_1_hour_average'

  'wind_speed_-_24_hour_average'

  'wind_speed_standard_deviation_-_15_minute'

  'u-component_of_wind'

  'u-component_of_wind_-_1_hour_average'

  'u-component_of_wind_-_24_hour_average'

  'u-component_of_wind_mean_unit_vector_wind_-_15_minute'

  'u-component_of_wind_standard_deviation_-_15_minute'

  'v-component_of_wind'

  'v-component_of_wind_-_1_hour_average'

  'v-component_of_wind_-_24_hour_average'

  'v-component_of_wind_mean_unit_vector_wind_-_15_minute'

  'v-component_of_wind_standard_deviation_-_15_minute'

  'visibility'

  'vertical_visibility'

  'wmo_station_number'

  'station_elevation'

  'latitude'

  'longitude'

  'data_platform_type'

  'platform_true_direction'

  'platform_true_speed'

  'correction_flag'

  'total_precipitation'

  'accumulated_precipitation_-_5_minute'

  'accumulated_precipitation_-_15_minute'

  'accumulated_precipitation_-_1_hour'

  'accumulated_precipitation_-_1_hour_ASOS_start_time'

  'accumulated_precipitation_-_3_hour'

  'accumulated_precipitation_-_6_hour'

  'accumulated_precipitation_-_12_hour'

  'accumulated_precipitation_-_18_hour'

  'accumulated_precipitation_-_24_hour'

  'accumulated_precipitation_-_monthly'

  'accumulated_precipitation_-_since_local_midnight'

  'accumulated_precipitation_-_since_utc_midnight'

  'accumulated_precipitation_-_yesterday_local_calendar_day'

  'accumulated_precipitation_-_user-defined_day'

  'user-defined_day_start_-_HHMM'

  'precipitation_rate'

  'precipitation_intensity'

  'precipitation_type'

  'sky_cover_layer_base'

  'height_of_the_lowest_cloud_layer'

  'low_level_cloud_type'

  'middle_level_cloud_type'

  'high_level_cloud_type'

  'fraction_of_sky_covered_by_clouds'

  'minimum_temperature_-_24_hour'

  'maximum_temperature_-_24_hour'

  'fuel_moisture'

  'fuel_temperature'

  'soil_moisture_tension'

  'soil_moisture_percent'

  'soil_moisture_percent_-_2_inch'

  'soil_moisture_percent_-_4_inch'

  'soil_moisture_percent_-_8_inch'

  'soil_moisture_percent_-_20_inch'

  'soil_moisture_percent_-_40_inch'

  'soil_temperature'

  'soil_temperature_-_2_inch'

  'soil_temperature_-_4_inch'

  'soil_temperature_-_8_inch'

  'soil_temperature_-_20_inch'

  'soil_temperature_-_40_inch'

  'wind_direction_at_gust'

  'wind_gust'

  'maximum_wind_direction'

  'wind_direction_at_hourly_maximum_wind_speed'

  'maximum_wind_speed'

  'maximum_wind_speed_-_1_hour'

  'maximum_wind_speed_-_24_hour'

  'direction_of_primary_swell_waves'

  'primary_swell_wave_height'

  'primary_swell_wave_period'

  'direction_of_secondary_swell_waves'

  'secondary_swell_wave_height'

  'secondary_swell_wave_period'

  'sea_surface_temperature'

  'tidal_departure_from_predicted_level'

  'tide_indicator'

  'wave_height'

  'wave_period'

  'wave_steepness'

  'wind_wave_period'

  'wind_wave_height'

  'high_resolution_wave_height'

  'equivalent_wind_speed_at_10m'

  'equivalent_wind_speed_at_20m'

  'snow_cover'

  'snowfall_-_6_hour'

  'snowfall_-_24_hour'

  'diffuse_solar_radiation_-_instantaneous'

  'diffuse_solar_radiation_-_5_minute_average'

  'diffuse_solar_radiation_-_15_minute_average'

  'diffuse_solar_radiation_-_1_hour_average'

  'diffuse_solar_radiation_-_24_hour_average'

  'direct_solar_radiation_-_instantaneous'

  'direct_solar_radiation_-_5_minute_average'

  'direct_solar_radiation_-_15_minute_average'

  'direct_solar_radiation_-_1_hour_average'

  'direct_solar_radiation_-_24_hour_average'

  'global_solar_radiation_-_instantaneous'

  'global_solar_radiation_-_5_minute_average'

  'global_solar_radiation_-_15_minute_average'

  'global_solar_radiation_-_1_hour_average'

  'global_solar_radiation_-_24_hour_average'

  'photosynthetically_active_radiation'

  'solar_radiation_-_unknown_type'

  'dew_point_from_tenths_of_a_degree_celsius'

  'temperature_from_tenths_of_a_degree_celsius'

  'wet_bulb_temperature'

  'gpsmet_precipitable_water_vapor'

  'gpsmet_total_signal_delay'

  'gpsmet_dry_signal_delay'

  'gpsmet_wet_signal_delay'

  'gpsmet_mean_weighted_temperature'

  'gpsmet_formal_error'

  'gpsmet_wet_delay_mapping_function'

  'road_temperature_-_sensor_1'

  'road_temperature_-_sensor_2'

  'road_temperature_-_sensor_3'

  'road_temperature_-_sensor_4'

  'road_liquid_freeze_temperature_-_sensor_1'

  'road_liquid_freeze_temperature_-_sensor_2'

  'road_liquid_freeze_temperature_-_sensor_3'

  'road_liquid_freeze_temperature_-_sensor_4'

  'road_liquid_chem_factor_-_sensor_1'

  'road_liquid_chem_factor_-_sensor_2'

  'road_liquid_chem_factor_-_sensor_3'

  'road_liquid_chem_factor_-_sensor_4'

  'road_liquid_chem_percent_-_sensor_1'

  'road_liquid_chem_percent_-_sensor_2'

  'road_liquid_chem_percent_-_sensor_3'

  'road_liquid_chem_percent_-_sensor_4'

  'road_liquid_ice_percent_-_sensor_1'

  'road_liquid_ice_percent_-_sensor_2'

  'road_liquid_ice_percent_-_sensor_3'

  'road_liquid_ice_percent_-_sensor_4'

  'road_liquid_depth_-_sensor_1'

  'road_liquid_depth_-_sensor_2'

  'road_liquid_depth_-_sensor_3'

  'road_liquid_depth_-_sensor_4'

  'road_state_-_sensor_1'

  'road_state_-_sensor_2'

  'road_state_-_sensor_3'

  'road_state_-_sensor_4'

  'road_sub-surface_temperature_-_sensor_1'

  'road_sub-surface_temperature_-_sensor_2'

  'road_sub-surface_temperature_-_sensor_3'

  'road_sub-surface_temperature_-_sensor_4'

  'battery_voltage'

  'secondary_battery_voltage'

  'river_stage'

  'station_specific_number_1'

  'station_specific_number_2'

  'commissioned_status'

  'station_quality_indicator'

  'door_open-closed_indicator'

  'rim_heating_on-off_indicator'

  'precipitation_bucket_level'

  'precipitation_rim_temperature'

  'vibrating_wire_depth_-_1'

  'vibrating_wire_depth_-_2'

  'vibrating_wire_depth_-_3'

  'water_elevation_relative_to_mean_lower_low_water'

  'number_of_observation_-_15_minute'

  'average_seconds_between_observations_in_15_minute_period'

  'number_of_sky_cover_observations'

  'automated_station_type'

  'report_type'

  'present_weather'

  'sky_cover'

  'station_location'

  'subprovider'

  'time_of_24-hour_minimum_temperature'

  'time_of_24-hour_maximum_temperature'

  'first_observation_time_in_15_minute_period'

  'last_observation_time_in_15_minute_period'

  'raw_metar_message'
```
    
**-qc** = Quality Control Level. Default='return observations passing all quality control checks'.

    This represents the level of quality control checks for an observation. The default is the highest level
    of QC checks.

    *QC Check Levels*
    
    'return all observations regardless of quality control results'
    
    'return observations passing level 1'
    
    'return observations passing levels 1 and 2'
    
    'return observations passing levels 1 through 3'
    
    'return observations passing all quality control checks
    
**-p** = Path. The parent directory for the MADIS data.

    Default [Single Station]='MADIS Data/Single Station Timeseries'. 
    
    Default [Multi Station]='MADIS Data/Multi Station Timeseries'. 

**-f** = Filename. Default='default'. When set to 'default' the filename convention is as follows:

*For Single Station*

`filename = {STATION_ID}-{START_TIME}-{END_TIME}.csv`

Change 'default' to 'custom_file_name.csv' for manual file naming.

*For Multi-Station*

 If `query_type='state'` -> `filename = {STATE}-{START_TIME}-{END_TIME}.csv`
 
 If `query_type='latlon' -> `filename = bounding_box-{SW_LAT}-{SW_LON}-{NE_LAT}-{NE_LON}-{START_TIME}-{END_TIME}.csv`

Change 'default' to 'custom_file_name.csv' for manual file naming. 
    
**-ct** = Convert Temperature. (Default=True).

When set to True any temperature fields are converted from Kelvin to either Celsius or Fahrenheit.

**-tu** = Temperature Units. (Default=Fahrenheit).

When -ct True this is where you declare the units for temperature to be converted to. 

**-m** = Download Method. Default='chunk'. 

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
    
**--proxy** = Proxy Server (Default=None).

Client assumes user is not trying to download data through a proxy server.

If you are using a proxy server you can define it by using `--proxy https://proxy-server-address:proxy-server-port`

**Examples**

1) Download KLAX 5-Minute Observations from 11/01/2026 00:00 UTC through 12/01/2026 00:00 UTC

   `wxdata-madis fetch single -sid klax -s 2026-11-01_00:00 -e 2026-12-01_00:00`
    
