from re import findall

import easygui
from easygui import choicebox, msgbox, enterbox
from statistics import mean

from boundary.fir_data import fir_data_radars
from check_fir_crossing import check_fir_crossing
from plot_histogram import create_histogram
from print_in_polar import draw_transponder_in_polar, draw_flight_in_polar

# define code for processing
def get_flight_id(flight_ref = 'XXXX8888'):
    flight_id_mark = False
    while not flight_id_mark:
        try:
            # creating an enter box
            flight_ref = enterbox('Enter FlightID code (8 digits in alphanumeric format)', 'FlightID code', flight_ref)
            if not flight_ref:
                exit()
            if len(flight_ref) <= 8 and flight_ref.isalnum():
                flight_ref = flight_ref.upper()
                flight_id_mark = True
            else:
                ex = 'Incorrect format for FlightID code:\t' + flight_ref
                print(ex)
                output = msgbox('Incorrect input', 'Warning')
        except Exception as ex:
            output = msgbox('Incorrect input', 'Warning')
            print(ex)
    return flight_ref

flight_id = get_flight_id()

# open file
path = easygui.fileopenbox(default=f"combined*short.csv")
if not path:
    exit()

with open(path, 'r') as f:
    source_data = f.readlines()

# data parsing
source_data_items = source_data[0].split(',')
index_id = source_data_items.index('aircraft_identification')
index_rho = source_data_items.index('coordinates rho')
index_theta = source_data_items.index('coordinates theta')
index_sic = source_data_items.index('sic')
index_ssr_code = source_data_items.index('ssr_code')

# print(index_rho, index_theta, index_id, index_sic, index_ssr_code)

while flight_id:
    rho_data = []
    theta_data = []
    ssr_code_data = []
    sic_data = []
    time_of_day = []
    for i in range(1,(len(source_data))):
        if source_data[i].strip():
            data_string = source_data[i].split(',')
            if data_string[index_id].strip() == flight_id:
                # print(source_data[i])
                rho_data.append(float(data_string[index_rho]))
                theta_data.append(float(data_string[index_theta]))
                sic_data.append(data_string[index_sic])
                if data_string[index_ssr_code] not in ssr_code_data:
                    ssr_code_data.append(data_string[index_ssr_code])

    # print(flight_id, ssr_code_data, sic_data, rho_data, theta_data)

    # checking ID consistency
    ssr_list = set(ssr_code_data)
    print(flight_id, ssr_list)
    if len(ssr_list) > 1:
        # creating a message box
        output = msgbox(f'More than one SSR code found: {ssr_list}', 'Warning')

    # checking the radar source
    sic_list = sorted(set(sic_data))

    if len(sic_list) == 0:
        # creating a message box
        output = msgbox(f'No radar data found for {flight_id}', 'Warning')
    elif len(sic_list) == 1:
        print(f"Hit count for {fir_data_radars[sic_list[0]]["name"]} radar:\t\t{len(theta_data)}")
        data = tuple(zip(theta_data, rho_data))
        draw_flight_in_polar(data, f"{flight_id} - {fir_data_radars[sic_list[0]]["name"]}", True, sic_list[0])
    elif len(sic_list) > 1:
        radar_dialog = True
        while radar_dialog:
            # creating a choice box
            sic_radar_list = [f"{j} - {fir_data_radars[j]["name"]}" for j in sic_list]
            sic_output = choicebox('Choose radar code', 'SIC code list', sic_radar_list)
            if sic_output:
                sic_output = sic_output[:2]
                ind = list(filter(lambda k: sic_data[k] == sic_output, range(len(sic_data))))
                theta_final = list(map(lambda k: theta_data[k], ind))
                rho_final = list(map(lambda k: rho_data[k], ind))
                print(f"Hit count for radar {fir_data_radars[sic_output]["name"]}:\t\t{len(theta_final)}")
                data = tuple(zip(theta_final, rho_final))
                draw_flight_in_polar(data, f"{flight_id} - {fir_data_radars[sic_output]["name"]}", True, sic_output)
            else:
                radar_dialog = False
    # check another flight_id
    flight_id = get_flight_id(flight_id)