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
    print(f"Please visit: https://edrewitz.github.io/WxData/MADIS%20CLI for full detailed documentation.")
    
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
    
    -s = Start Time. Start Time in 'YYYY-mm-dd_HH:MM' format
    
    -e = End Time. End Time in 'YYYY-mm-dd_HH:MM' format
    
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
        
        See https://edrewitz.github.io/WxData/MADIS%20CLI for available variables.
        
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
                  
                  See https://edrewitz.github.io/WxData/MADIS%20CLI for available variables."""
                  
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
        start_time = start_time.replace('_', ' ')
        end_time = end_time.replace('_', ' ')
    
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
    help="Start Time in 'YYYY-mm-dd_HH:MM' format"
)

@_click.option(
    "--end_time",
    "-e",
    type=str,
    help="End Time in 'YYYY-mm-dd_HH:MM' format"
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
                  
                  See https://edrewitz.github.io/WxData/MADIS%20CLI for available variables."""
                  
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
        start_time = start_time.replace('_', ' ')
        end_time = end_time.replace('_', ' ')
    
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