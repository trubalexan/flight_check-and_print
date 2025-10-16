import matplotlib.pyplot as plt

def create_histogram(plot_data, title_text, radar_name, ssr_code):
    plt.hist(plot_data)
    plt.title(f"{title_text} variation for {radar_name} radar {ssr_code} code", va='bottom')
    plt.show()

if __name__ == "__main__":
    data_block = (167.62255766, 175.32495609, 152.84661337, 165.50264047, 163.17457988,
                  162.29867872, 172.83638413, 168.67303667, 164.57361342, 180.81120541,
                  170.57782187, 167.53075749, 176.15356275, 176.95378312, 158.4125473)
    create_histogram(data_block, 'data', 'TH', 7777)