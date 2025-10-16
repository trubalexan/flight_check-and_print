import easygui
from easygui import choicebox, msgbox, multchoicebox

from print_in_polar import draw_transponder_in_polar, draw_flight_in_polar

# open file
path = easygui.fileopenbox()
if not path:
    exit()

with open(path, 'r') as f:
    source_data = f.readlines()

# data parsing
source_data_items = source_data[0].split(',')
index_type = source_data_items.index('target_type')
index_rho = source_data_items.index('coordinates rho')
index_theta = source_data_items.index('coordinates theta')
index_sic = source_data_items.index('sic')
# print(index_rho, index_theta, index_type, index_sic)



types_list = {'Single PSR detection', 'SSR + PSR detection', 'ModeS All-Call + PSR', 'ModeS Roll-Call +PSR'}
# creating a type choice box
psr_types_list = [f"{j}" for j in types_list]
psr_types_output = multchoicebox('Choose target type', 'Code types', sorted(psr_types_list), preselect=None)
if not psr_types_output:
    exit()
# psr_types_list = ["Single PSR detection"]
rho_data = []
theta_data = []
type_data = []
sic_data = []
for i in range(1,(len(source_data))):
    if source_data[i].strip():
        data_string = source_data[i].split(',')
        if data_string[index_type] in psr_types_output:
        # if "PSR" in data_string[index_type]:
            # print(source_data[i])
            rho_data.append(float(data_string[index_rho]))
            theta_data.append(float(data_string[index_theta]))
            sic_data.append(data_string[index_sic])

# print(sic_data, rho_data, theta_data)

# checking ID consistency
code_list = set(sic_data)
print(code_list)
if len(code_list) > 1:
    # creating a message box
    output = msgbox(f'More than one ID found: {code_list}', 'Warning')


# checking the radar source
sic_list = sorted(set(sic_data))
radars_list = {'33': 'SAG',
               '34': 'TH',
               '35': 'TA',
               '36': 'TP',
               '37': 'SEN'}
if len(sic_list) == 0:
    # creating a message box
    output = msgbox('No primary radar data found', 'Warning')
elif len(sic_list) == 1:
    print(f"Hit count:\t\t{len(theta_data)}")
    data = tuple(zip(theta_data, rho_data))
    draw_flight_in_polar(data, f"{sic_list[0]} - {radars_list[sic_list[0]]} - {psr_types_output}: {len(theta_data)} plots", True,
                              sic_list[0])
elif len(sic_list) > 1:
    radar_dialog = True
    while radar_dialog:
        # creating a choice box
        sic_radar_list = [f"{j} - {radars_list[j]}" for j in sic_list]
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
            draw_flight_in_polar(data, f"{sic_list[0]} - {radars_list[sic_output]} - {psr_types_output}",
                                 True, sic_output, max_range=80)
            # create_histogram(theta_final, 'Azimuth', radars_list[sic_output], ssr_code)
            # create_histogram(rho_final, 'Range', radars_list[sic_output], ssr_code)
        else:
            radar_dialog = False
