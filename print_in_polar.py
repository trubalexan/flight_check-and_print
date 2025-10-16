from numpy import pi
import matplotlib.pyplot as plt

from boundary.fir_data import fir_data_radars, radars_list

def draw_boundary(sic_code, ax_refer):
    with open(radars_list[sic_code], 'r') as f:
        boundary_data = f.readlines()
        boundary_rho_data = []
        boundary_theta_data = []
        for i in range(1, (len(boundary_data))):
            if boundary_data[i].strip():
                data_string = boundary_data[i].split(',')
            boundary_rho_data.append(float(data_string[4]))
            boundary_theta_data.append(float(data_string[3]) * pi / 180)
    ax_refer.plot(boundary_theta_data, boundary_rho_data, 'b-.')
    ax_refer.plot(fir_data_radars[sic_code]["fir_boundary_theta"], fir_data_radars[sic_code]["fir_boundary_rho"], 'b-.')



def draw_transponder_in_polar(polar_data, title_text, boundary=False, radar_sic=None):

    fig, axs = plt.subplots(1, 2, figsize=(20, 12), subplot_kw={'projection': 'polar'},
                            layout='constrained')

    points_angles = []
    points_ranges = []
    for plots_number in range(len(polar_data)):
        draw_point = polar_data[plots_number]
        # print(draw_point)
        points_angles.append(draw_point[0] * pi / 180)
        points_ranges.append(draw_point[1])
        # print(points_angles, points_ranges)
    range_max = max(points_ranges) * 1.05
    range_min = min(points_ranges) / 1.05
    theta_max = max(points_angles) * 180 / pi + 5
    if theta_max > 360:
        theta_max = 360
    theta_min = min(points_angles) * 180 / pi
    if theta_min >= 15:
        theta_min = theta_min - 5
    elif theta_min < 10:
        theta_min = 0
    # print(range_min, range_max, floor(theta_min /10) * 10, round(theta_max /10) * 10)

    ax = axs[0]
    ax.plot(points_angles, points_ranges, 'g.')
    if boundary:
        draw_boundary(radar_sic, ax)
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.grid(True)

    ax.set_title(title_text, va='bottom')

    ax = axs[1]
    ax.plot(points_angles, points_ranges, 'g.')
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_rmax(range_max)
    ax.set_rmin(range_min)  # Change the radial axis to only go from 1 to 2
    ax.set_rorigin(0)  # Set the origin of the radial axis to 01
    ax.set_thetamin(theta_min)
    ax.set_thetamax(theta_max)

    ax.grid(True)
    ax.set_title(f"Zoomed {title_text}", va='bottom')
    plt.show()


def draw_flight_in_polar(flight_data, title_text, boundary=False, radar_sic=None, max_range=80):
    flight_points_angles = []
    flight_points_ranges = []
    for plots_number in range(len(flight_data)):
        draw_point = flight_data[plots_number]
        # print(draw_point)
        flight_points_angles.append(draw_point[0] * pi / 180)
        flight_points_ranges.append(draw_point[1])
        # print(points_angles, points_ranges)
    ax = plt.subplot(111, polar=True)
    ax.set_rmax(max_range)
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_title(title_text, va='bottom')
    ax.plot(flight_points_angles[0], flight_points_ranges[0], 'r*')
    ax.plot(flight_points_angles[1:-1], flight_points_ranges[1:-1], 'g.')
    ax.plot(flight_points_angles[-1], flight_points_ranges[-1], 'y*')
    if boundary:
        draw_boundary(radar_sic, ax)
    plt.get_current_fig_manager().window.state('zoomed')
    plt.show()


if __name__ == "__main__":
    angles = [45.44, 90.72] #, 180, 320]
    ranges = [225, 300] #, 175, 180]
    data = tuple(zip(angles, ranges))
    # draw_transponder_in_polar(data, "37", True, '37')
    angles = [45.44, 180, 320]
    ranges = [225, 175, 180]
    data_single = tuple(zip(angles, ranges))
    draw_flight_in_polar(data_single, "34", True, '34')
