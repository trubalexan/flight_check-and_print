from boundary.fir_data import radars_list, fir_data_radars
from print_in_polar import draw_flight_in_polar
import numpy


def check_fir_crossing(flight_radar_data, title, radar_sic_code, if_print):
    with open(radars_list[radar_sic_code], 'r') as f:
        boundary_data = f.readlines()
    boundary_rho_data = []
    boundary_theta_data = []
    for i in range(1, (len(boundary_data))):
        if boundary_data[i].strip():
            data_string = boundary_data[i].split(',')
        boundary_rho_data.append(float(data_string[4]))
        boundary_theta_data.append(float(data_string[3]))
    # print(boundary_theta_data)

    flight_data_in_fir = []
    for j in flight_radar_data:
        if j[1] > max(boundary_rho_data):
            continue
        flight_array = numpy.asarray(boundary_theta_data)

        idx = (numpy.abs(flight_array - j[0])).argmin()

        # print(j, boundary_theta_data[idx], boundary_rho_data[idx])
        if boundary_rho_data[idx] >= j[1]:
            flight_data_in_fir.append((j))
    # print(flight_data_in_fir)

    if flight_data_in_fir:
        if if_print:
            print("In FIR", flight_data_in_fir[0], flight_data_in_fir[-1])
            # draw filtered  data
            draw_flight_in_polar(flight_data_in_fir, "FIR crossing "+title, True, radar_sic_code, 250)
        entry_time = min(map(lambda x: x[2], flight_data_in_fir))
        exit_time = max(map(lambda x: x[2], flight_data_in_fir))
        return True, entry_time, exit_time
    else:
        if if_print:
            print("Not in FIR")
        return False



if __name__ == "__main__":
    angles = [20, 180, 352, 0]
    ranges = [50, 175, 180, 59.3]
    data_single = tuple(zip(angles, ranges))
    check_fir_crossing(data_single, "34", '34')