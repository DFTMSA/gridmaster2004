import argparse
import os
from PIL import Image
import subprocess
import numpy as np


parser = argparse.ArgumentParser(prog='2004scape')
parser.add_argument('map_name')

NUM_TILE = 64

def main(map_name: str) -> None:

    if not os.path.isdir(map_name):
        raise ValueError(f"Directory {map_name} does not exist.")

    # aseprite_file = f"{map_name}.aseprite"
    # if not os.path.isfile(f"{map_name}/{aseprite_file}"):
    #     raise ValueError(f"{map_name}/{aseprite_file} not found.")
    #
    # cmd = ["aseprite","-b", aseprite_file, "--save-as", "{layer}.png"]
    # subprocess.run(cmd, cwd=map_name, capture_output=True)


    overlay_file = f"{map_name}/overlay"
    overlay_shape_file = f"{map_name}/overlay_shape"
    overlay_rotation_file = f"{map_name}/overlay_rotation"
    underlay_file = f"{map_name}/underlay"
    height_file = f"{map_name}/height"
    flag_file = f"{map_name}/flag"

    overlay = read_layer(overlay_file)
    overlay_shape = read_layer(overlay_shape_file)
    overlay_rotation = read_layer(overlay_rotation_file)
    underlay = read_layer(underlay_file)
    height = read_layer(height_file)
    flag = read_layer(flag_file)

    map_dict = {"demon_ruins": "../content/maps/m51_160.jm2", "deep_cathedral": "../content/maps/m47_45.jm2"}

    # with open(f"{map_name}/loc_data.txt", "r") as file:
    #     loc_data = file.readlines()

    # Read current map file
    with open(map_dict[map_name], "r") as file:
        lines = file.readlines()
    # Remove map data
    start = -1
    end = -1
    for lineno, line in enumerate(lines):
        if "MAP" in line:
            start = lineno
        if line == "\n":
            if start != -1:
                end = lineno
                break

    lines = lines[end:]

    # Add map data
    with open(map_dict[map_name], "w") as file:
        file.write("==== MAP ====\n")
        for level in range(4):
            for i in range(NUM_TILE):
                for j in range(NUM_TILE):
                    line = ""
                    if height[j, i, level] > 0:
                        line = line + f" h{height[j, i, level]}"
                    if overlay[j, i, level] > 0:
                        line = line + f" o{overlay[j, i, level]}"
                    if overlay_shape[j, i, level] > 0:
                        line = line + f";{overlay_shape[j, i, level]}"
                    if overlay_rotation[j, i, level] > 0:
                        line = line + f";{overlay_rotation[j, i, level]}"
                    if flag[j, i, level] > 0:
                        line = line + f" f{flag[j, i, level]}"
                    if underlay[j, i, level] > 0:
                        line = line + f" u{underlay[j, i, level]}"
                    if line != "":
                        line = f"{level} {i} {j}:" + line + "\n"
                    file.write(line)
        file.write("\n")
        file.writelines(lines)


def read_layer(run_name: str):
    data = np.zeros(shape=(NUM_TILE, NUM_TILE, 4), dtype=np.int16)
    for level in range(4):
        filename = f"{run_name}_{level}.png"
        if os.path.isfile(filename):
            im = Image.open(filename).convert('L')
            # im = im.rotate(270)
            pix = im.load()
            for i in range(NUM_TILE):
                for j in range(NUM_TILE):
                    data[j, i, level] = pix[i, NUM_TILE-1-j]
    return data


if __name__ == "__main__":
    args = parser.parse_args()
    map_name = args.map_name
    main(map_name)
