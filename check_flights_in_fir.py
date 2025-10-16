import easygui
from easygui import choicebox, msgbox, enterbox, ynbox

from boundary.fir_data import fir_data_radars
from check_fir_crossing import check_fir_crossing
from print_in_polar import draw_flight_in_polar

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



# open file
file_dir = easygui.diropenbox()
if not file_dir:
    exit()
path = easygui.fileopenbox(default=f"{file_dir}/combined*short.csv")
if not path:
    exit()

with open(path, 'r') as f:
    source_data = f.readlines()

# data parsing indexes
source_data_items = source_data[0].split(',')
index_id = source_data_items.index('aircraft_identification')
index_rho = source_data_items.index('coordinates rho')
index_theta = source_data_items.index('coordinates theta')
index_sic = source_data_items.index('sic')
# index_ssr_code = source_data_items.index('ssr_code')
index_time_of_day = source_data_items.index('time_of_day')
# print(index_rho, index_theta, index_id, index_sic, index_ssr_code)


# choosing data to proceed
check_single_flight = ynbox("Check particular flight?", choices=("[<F1>] Yes", "[<F2>] No"),
                                    default_choice='[<F1>] Yes', cancel_choice='[<F2>] No')
flight_id_list = []
if check_single_flight:
    flight_id_list.append(get_flight_id())
    check_all_mark = False
    check_times = True
    print("Checking single flight")
else:
    for i in range(1, (len(source_data))):
        if source_data[i].strip():
            data_string = source_data[i].split(',')
            flight_id_list.append(data_string[index_id].strip())
    check_all_mark = True
    check_times = easygui.ynbox("Check for entry-exit time?", choices=("[<F1>] Yes", "[<F2>] No"),
                                default_choice='[<F1>] Yes', cancel_choice='[<F2>] No')
    print("Checking all flights")

flight_id_list = list(set(flight_id_list))
# filter non relevant data
if check_all_mark:
    for id_exclude in ('not exists', 'POTI1', 'POTI2', 'TXP 1000', 'BEACON2', 'BEACON1', ''):
        if id_exclude in flight_id_list:
            # print(True if id_exclude in flight_id_list else False)
            idx_exclude = flight_id_list.index(id_exclude)
            # print(idx_exclude)
            flight_id_list.pop(idx_exclude)
            # print(True if id_exclude in flight_id_list else False)
        pass

print(check_all_mark, flight_id_list)
# check flights in FIR
flights_in_fir = []
flights_not_in_fir = []
print("----- Starting analysis -----")
for flight_id in flight_id_list:
    # if not flight_id == "UAA4@@HF":
    #     continue
    entry_time_list = []
    exit_time_list = []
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
                time_of_day.append(data_string[index_time_of_day])
    # print(flight_id, ssr_code_data, sic_data, rho_data, theta_data)

    # checking the radar source
    sic_list = sorted(set(sic_data))
    if not check_all_mark:
        radar_dialog = True
        while radar_dialog:
            # creating a choice box
            sic_radar_list = [f"{j} - {fir_data_radars[j]["name"]}" for j in sic_list]
            if len(sic_radar_list) > 1:
                sic_output = choicebox('Choose radar code', 'SIC code list', sic_radar_list)
            elif sic_radar_list:
                sic_output = sic_radar_list[0]
                radar_dialog = False
            else:
                # creating a message box
                output = msgbox(f'No radar data found for {flight_id}', 'Warning')
                exit()
            if sic_output:
                sic_output = sic_output[:2]
                ind = list(filter(lambda k: sic_data[k] == sic_output, range(len(sic_data))))
                theta_final = list(map(lambda k: theta_data[k], ind))
                rho_final = list(map(lambda k: rho_data[k], ind))
                time_of_day_final = list(map(lambda k: time_of_day[k], ind))
                print(f"Hit count for radar {fir_data_radars[sic_output]["name"]}:\t\t{len(theta_final)}")
                data = tuple(zip(theta_final, rho_final, time_of_day_final))
                draw_flight_in_polar(data, f"{flight_id} - {fir_data_radars[sic_output]["name"]}", True, sic_output)
                answer = check_fir_crossing(data, f"{flight_id} - {fir_data_radars[sic_output]["name"]}", sic_output, True)
                if answer:
                    print(answer)
                    print(f"Entry time:\t{answer[1]}\nExit time:\t{answer[2]}")
                    # flights_in_fir.append(flight_id)
                # get timing
                if time_of_day:
                    print(f'First plot time:\t{min(time_of_day)}\nLast plot time:\t{max(time_of_day)}\n')
            else:
                radar_dialog = False
    else:
        print(f"checking:\t{flight_id}")
        in_fir_mark = False
        for sic_output in sic_list:
            sic_output = sic_output[:2]
            ind = list(filter(lambda k: sic_data[k] == sic_output, range(len(sic_data))))
            theta_final = list(map(lambda k: theta_data[k], ind))
            rho_final = list(map(lambda k: rho_data[k], ind))
            time_of_day_final = list(map(lambda k: time_of_day[k], ind))
            data = tuple(zip(theta_final, rho_final, time_of_day_final))
            # if flight_id == "UAA4@@HF":
            #     draw_flight_in_polar(data, f"{flight_id} - {fir_data_radars[sic_output]["name"]}", True, sic_output)
            answer = check_fir_crossing(data, f"{flight_id} - {fir_data_radars[sic_output]["name"]}", sic_output, False)
            # print(answer)
            if answer:
                in_fir_mark = True
                entry_time_list.append(answer[1])
                exit_time_list.append(answer[2])
                if not check_times:
                    continue
        if in_fir_mark:
            entry_time = min(entry_time_list)
            exit_time = max(exit_time_list)
            flights_in_fir.append((flight_id, entry_time, exit_time))
        else:
            flights_not_in_fir.append(flight_id)

print("----- Analysis finished -----")


if check_all_mark:
    print(len(flights_in_fir), "\tflights in fir:\t", flights_in_fir)
    print(len(flights_not_in_fir), "flights not in fir:\t", flights_not_in_fir)
    with open(f'{file_dir}/FIR_flights.csv', 'w', encoding='UTF8') as f:
        for fl in range(len(flights_in_fir)):
            ddd = flights_in_fir[fl]
            # write the data
            if check_times:
                entry_time_data = flights_in_fir[fl][1].split(":")
                exit_time_data = flights_in_fir[fl][2].split(":")
                entry_at = f"{entry_time_data[0]}:{entry_time_data[1]}"
                exit_at = f"{exit_time_data[0]}:{exit_time_data[1]}"
                if int(exit_time_data[0]) - int(entry_time_data[0]) > 3:
                    print("Warning:\tpossible multiple flights for\t", flights_in_fir[fl][0])
                    print(f"Entry time:\t{entry_at}\nExit time:\t{exit_at}")
                    f.write(f"{flights_in_fir[fl][0]}, {entry_at}, {exit_at}\n")
                f.write(f"{flights_in_fir[fl][0]}, {entry_at}, {exit_at}\n")
            else:
                f.write(f"{flights_in_fir[fl][0]}\n")

    with open(f'{file_dir}/non_FIR_flights.csv', 'w', encoding='UTF8') as f:
        for fl in range(len(flights_not_in_fir)):
            # write the data
            f.write(f"{flights_not_in_fir[fl]}\n")