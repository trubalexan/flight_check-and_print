import statistics

import easygui
from easygui import choicebox, msgbox, enterbox

from boundary.fir_data import fir_data_radars
from plot_histogram import create_histogram
from print_in_polar import draw_transponder_in_polar


def calculate_statistics(raw_data, value_name, radar_code, track_code):
    print(f"{value_name} statistics for {radar_code} radar {track_code} code")
    min_value = min(raw_data)
    max_value = max(raw_data)
    mean_value = statistics.mean(raw_data)
    deviation_value = statistics.stdev(raw_data)
    print(f"min:\t{min_value:.2f}")
    print(f"max:\t{max_value:.2f}")
    print(f"mean:\t{mean_value:.2f}")
    print(f"deviation:\t{deviation_value:.5f}")

# define code for processing
ssr_code = '7772'
oct_num_limit = oct(int('7777',8))
ssr_mark = False
while not ssr_mark:
    try:
        # creating an enter box
        ssr_code = enterbox('Enter SSR code (4 digits in octal format)', 'SSR code', ssr_code)
        if not ssr_code:
            exit()
        if len(ssr_code) == 4 and oct(int(ssr_code,8)) <= oct_num_limit:
            ssr_mark = True
        else:
            ex = 'Incorrect format for SSR code:\t' + ssr_code
            print(ex)
            output = msgbox('Incorrect input', 'Warning')
    except Exception as ex:
        output = msgbox('Incorrect input', 'Warning')
        print(ex)



# open file
path = easygui.fileopenbox()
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


rho_data = []
theta_data = []
id_data = []
sic_data = []
for i in range(1,(len(source_data))):
    if source_data[i].strip():
        data_string = source_data[i].split(',')
        if data_string[index_ssr_code] == ssr_code:
            # print(source_data[i])
            rho_data.append(float(data_string[index_rho]))
            theta_data.append(float(data_string[index_theta]))
            sic_data.append(data_string[index_sic])
            if data_string[index_id] not in id_data:
                id_data.append(data_string[index_id])

# print(id_data, sic_data, rho_data, theta_data)

# checking ID consistency
id_list = set(id_data)
print(id_list)
if len(id_list) > 1:
    # creating a message box
    output = msgbox(f'More than one ID found: {id_list}', 'Warning')


# checking the radar source
sic_list = sorted(set(sic_data))
if len(sic_list) == 0:
    # creating a message box
    output = msgbox('No radar data found', 'Warning')
elif len(sic_list) == 1:
    calculate_statistics(theta_data, 'Azimuth', fir_data_radars[sic_list[0]]["name"], ssr_code)
    calculate_statistics(rho_data, 'Range', fir_data_radars[sic_list[0]]["name"], ssr_code)
    print(f"Hit count:\t\t{len(theta_data)}")
    data = tuple(zip(theta_data, rho_data))
    draw_transponder_in_polar(data, f"{ssr_code} - {fir_data_radars[sic_list[0]]["name"]}", True, sic_list[0])
    create_histogram(theta_data, 'Azimuth', fir_data_radars[sic_list[0]]["name"], ssr_code)
    create_histogram(rho_data, 'Range', fir_data_radars[sic_list[0]]["name"], ssr_code)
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
            print(f"Hit count:\t\t{len(theta_final)}")
            # calculate_statistics(theta_final, 'Azimuth', radars_list[sic_output], ssr_code)
            # calculate_statistics(rho_final, 'Range', radars_list[sic_output], ssr_code)
            data = tuple(zip(theta_final, rho_final))
            draw_transponder_in_polar(data, f"{ssr_code} - {fir_data_radars[sic_output]["name"]}", True, sic_output)
            # create_histogram(theta_final, 'Azimuth', radars_list[sic_output], ssr_code)
            # create_histogram(rho_final, 'Range', radars_list[sic_output], ssr_code)
        else:
            radar_dialog = False
