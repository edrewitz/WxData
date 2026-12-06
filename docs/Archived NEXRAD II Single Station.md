---
title: Archived NEXRAD II Single Station Radar Data
---

# Archived NEXRAD II Single Station Radar Data

```python
def download_archived_single_station_nexrad2_radar_data(site_id,
                                                        start_time,
                                                        hours=3,
                                                        path=f"Radar Data/Archive",
                                                        proxies=None,
                                                        chunk_size=8192,
                                                        clear_recycle_bin=False,
                                                        mode='precipitation',
                                                        notifications='off',
                                                        extract_radar_objects=True):
```

This function downloads the latest NEXRAD2 Radar Data from NOAAs Open Data Amazon AWS Server and returns
a list of Py-ART objects for a user-specified site ID and user-specified period of time.

Required Arguments:

1) site_id (String) - The 4-letter ID of the radar site.

2) start_time (String or datetime object) - The time in 'YYYY-mm-dd:HH' of the last scan in the set.
    
    `Example: start_time='2025-08-01:18' & hours = 3 = Radar scans from 2025-08-01:15 - 2025-08-01:18.` 

Optional Arguments:

1) hours (Integer) - Default=3. The amount of hours to query (hours=3 --> start_time to start_time -3 hours).

2) path (String) - Default="Radar Data". The parent directory of the radar data on the local computer.

3) proxies (dict or None) - Default=None. If the user is using proxy server(s), the user must change the following:

  ```python
   proxies=None ---> proxies={
                           'http':'http://your-proxy-address:port',
                           'https':'http://your-proxy-address:port'
                           }
  ```
                           
4) chunk_size (Integer) - Default=8192. The size of the chunks when writing the GRIB/NETCDF data to a file.

5) clear_recycle_bin (Boolean) - Default=False. When set to True, 
    the contents in your recycle/trash bin will be deleted with each run of the program you are calling WxData. 
    This setting is to help preserve memory on the machine.
    
6) mode (String) - Default='precipitation'. When in 'precipitation' mode, data querying is based on 10 scans per hour.
    When in 'clear air' mode, data querying is based on 7 scans per hour.
    
7) notifications (String) - Default='on'. When set to 'on' a print statement to the user will tell the user their file saved to the path
    they specified. 
    
8) extract_radar_objects (Boolean) - Default=True. When set to True the radar objects are extracted using the pyart package and returned to the user.
    
**Returns**

A list of Py-ART Radar Objects for a user-specified station for a user-specified period of time.
