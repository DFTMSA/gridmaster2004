import argparse
import os
from typing import TYPE_CHECKING
from PIL import Image
import subprocess

if TYPE_CHECKING:
    from PIL.PixelAccess import PixelAccess

parser = argparse.ArgumentParser(prog='2004scape')
parser.add_argument('map_name')


def main(map_name: str) -> None:
    num_tile = 64

    map_dir = "../content/maps"
    filename = f"{map_dir}/{map_name}.jm2"
    if not os.path.isdir(filename):
        raise ValueError(f"Directory {filename} does not exist.")


    overlay_file = f"{map_name}/overlay.png"
    underlay_file = f"{map_name}/underlay.png"
    height_file = f"{map_name}/height.png"
    flag_file = f"{map_name}/flag.png"

    overlay = read_layer(overlay_file)
    underlay = read_layer(underlay_file)
    height = read_layer(height_file)
    flag = read_layer(flag_file)

    map_dict = {"demon_ruins": "m51_160.jm2"}

    with open(map_dict[map_name], "w") as file:
        file.write("==== MAP ====\n")
        for i in range(num_tile):
            for j in range(num_tile):
                line = f"0 {i} {j}:"
                if height[j, i] > 0:
                    line = line + f" h{height[j, i]}"
                if overlay[j, i] > 0:
                    line = line + f" o{overlay[j, i]}"
                if flag[j, i] > 0:
                    line = line + f" f{flag[j, i]}"
                if underlay[j, i] > 0:
                    line = line + f" u{underlay[j, i]}"
                line = line + "\n"
                file.write(line)


if __name__ == "__main__":
    args = parser.parse_args()
    map_name = args.map_name
    main(map_name)
