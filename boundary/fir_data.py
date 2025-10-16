from numpy import pi

fir_data_radars = {"33": {
                         "fir_boundary_theta": tuple(x * pi / 180 for x in  (268, 267.8, 269.7, 275, 292.5, 295.4)),
                         "fir_boundary_rho": (167.82, 167.73, 179.34, 221.72, 250, 250),
                         "name": "SJ"
                     },
                     "34": {
                         "fir_boundary_theta": tuple(x * pi / 180 for x in (265.7, 265.4, 267.7, 273.7, 292.7, 295.8)),
                         "fir_boundary_rho": (151.81, 151.74, 163.16, 205.08, 237.01, 237.21),
                         "name": "TH"
                     },
                     "35": {
                         "fir_boundary_theta": tuple(x * pi / 180 for x in (268, 267.8, 269.8, 275.4, 293.9, 296.9)),
                         "fir_boundary_rho": (152.87, 152.78, 164.42, 206.95, 240.69, 241.15),
                         "name": "TA"
                     },
                     "36": {
                         "fir_boundary_theta": tuple(x * pi / 180 for x in (190.1, 189.8, 208.9, 256, 308.6, 315.3)),
                         "fir_boundary_rho": (38.72, 39.27, 38.47, 62.82, 99.66, 104.18),
                         "name": "TP"
                     },
                     "37": {
                         "fir_boundary_theta": tuple(x * pi / 180 for x in (207.9, 207.5, 221.9, 255.4, 301.5, 307.9)),
                         "fir_boundary_rho": (48.83, 49.29, 51.92, 79.5, 109.79, 112.73),
                         "name": "SN"
                     }
}


radars_list = {'33': 'boundary/SJ_boundary_azimuth_range_capped250.csv',
                   '34': 'boundary/TH_boundary_azimuth_range_capped250.csv',
                   '35': 'boundary/TA_boundary_azimuth_range_capped250.csv',
                   '36': 'boundary/TP_boundary_azimuth_range_capped250.csv',
                   '37': 'boundary/SN_boundary_azimuth_range_capped250.csv'}

