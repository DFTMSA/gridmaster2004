import argparse
import os
from PIL import Image
import subprocess


parser = argparse.ArgumentParser(prog='2004scape')
parser.add_argument('map_name')

def main(map_name: str) -> None:
    num_tile = 64

    if not os.path.isdir(map_name):
        raise ValueError(f"Directory {map_name} does not exist.")

    # aseprite_file = f"{map_name}.aseprite"
    # if not os.path.isfile(f"{map_name}/{aseprite_file}"):
    #     raise ValueError(f"{map_name}/{aseprite_file} not found.")
    #
    # cmd = ["aseprite","-b", aseprite_file, "--save-as", "{layer}.png"]
    # subprocess.run(cmd, cwd=map_name, capture_output=True)


    overlay_file = f"{map_name}/overlay.png"
    overlay_shape_file = f"{map_name}/overlay_shape.png"
    overlay_rotation_file = f"{map_name}/overlay_rotation.png"
    underlay_file = f"{map_name}/underlay.png"
    height_file = f"{map_name}/height.png"
    flag_file = f"{map_name}/flag.png"

    overlay = read_layer(overlay_file)
    overlay_shape = read_layer(overlay_shape_file)
    overlay_rotation = read_layer(overlay_rotation_file)
    underlay = read_layer(underlay_file)
    height = read_layer(height_file)
    flag = read_layer(flag_file)

    map_dict = {"demon_ruins": "../content/maps/m51_160.jm2"}

    with open(f"{map_name}/loc_data.txt", "r") as file:
        loc_data = file.readlines()

    with open(map_dict[map_name], "w") as file:
        file.write("==== MAP ====\n")
        for i in range(num_tile):
            for j in range(num_tile):
                line = f"0 {i} {j}:"
                if height[j, i] > 0:
                    line = line + f" h{height[j, i]}"
                if overlay[j, i] > 0:
                    line = line + f" o{overlay[j, i]}"
                if overlay_shape[j, i] > 0:
                    line = line + f";{overlay_shape[j, i]}"
                if overlay_rotation[j, i] > 0:
                    line = line + f";{overlay_rotation[j, i]}"
                if flag[j, i] > 0:
                    line = line + f" f{flag[j, i]}"
                if underlay[j, i] > 0:
                    line = line + f" u{underlay[j, i]}"
                line = line + "\n"
                file.write(line)

        file.writelines(loc_data)

        file.writelines(["==== NPC ====\n",
                         "0 32 32: 1017\n",
                         "o 28 32: 1018\n"])

def read_layer(filename: str):
    im = Image.open(filename).convert('L')
    im = im.rotate(270)
    return im.load()



if __name__ == "__main__":
    args = parser.parse_args()
    map_name = args.map_name
    main(map_name)
