import argparse
import os
from PIL import Image
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser(prog='2004scape')
parser.add_argument('map_name')


def main(map_name: str) -> None:
    num_tile = 64

    map_dir = "../content/maps"
    filename = f"{map_dir}/{map_name}.jm2"
    if not os.path.isfile(filename):
        raise ValueError(f"File {filename} does not exist.")

    # read_map_info(filename)
    read_loc_info(filename)


def read_loc_info(filename: str) -> None:
    num_tile = 64

    with open(filename, "r") as file:
        lines = file.readlines()

    lines = [line.replace("\n", "") for line in lines]
    start = -1
    end = -1
    for lineno, line in enumerate(lines):
        if line == "==== LOC ====":
            start = lineno + 1
        if line == "":
            if start != -1:
                end = lineno
                break



    loc_info = lines[start:end]
    loc = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    for line in loc_info:
        parts = line.split(":")
        tile_id = parts[0].split()
        level = int(tile_id[0])
        if level > 0:
            break
        x = int(tile_id[1])
        y = int(tile_id[2])

        tile_vars = parts[1].split()
        loc[x, y] = tile_vars[0]
        if loc[x, y] != 1502:
            loc[x, y] = 0
        else:
            loc[x, y] = 255

    write_to_img("demon_ruins/loc.png", loc, num_tile)
    # locs = []
    # for line in loc_info:
    #     parts = line.split(":")
    #     loc = int(parts[1].split()[0])
    #     if loc not in locs:
    #         locs.append(loc)
    #
    # locs.sort()

    # df = pd.read_csv("../content/pack/loc.pack", index_col=0, sep="=", header=None)
    # for loc in locs:
    #     print(df.loc[loc, 1])





def read_map_info(filename: str) -> None:
    out_dir = map_name
    if not os.path.isdir(out_dir):
        os.mkdir(out_dir)

    overlay = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    overlay_shape = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    overlay_rotation = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    underlay = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    height = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
    flag = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)

    with open(filename, "r") as file:
        lines = file.readlines()

    del(lines[0])
    for line in lines:
        if line == "\n":
            break
        line = line.replace("\n", "")
        parts = line.split(":")
        print(line)

        tile_id = parts[0].split()
        print(tile_id)

        level = int(tile_id[0])
        if level > 0:
            break
        x = int(tile_id[1])
        y = int(tile_id[2])

        tile_vars = parts[1].split()
        for tile_var in tile_vars:
            if tile_var[0] == "h":
                height[x, y] = int(tile_var[1:])

            if tile_var[0] == "o":
                items = tile_var.split(";")
                overlay[x, y] = int(items[0][1:])
                if len(items) >= 2:
                    overlay_shape[x, y] = int(items[1])
                if len(items) == 3:
                    overlay_rotation[x, y] = int(items[2])

            if tile_var[0] == "f":
                flag[x, y] = int(tile_var[1:])

            if tile_var[0] == "u":
                underlay[x, y] = int(tile_var[1:])


    overlay_file = f"{map_name}/overlay.png"
    overlay_shape_file = f"{map_name}/overlay_shape.png"
    overlay_rotation_file = f"{map_name}/overlay_rotation.png"
    underlay_file = f"{map_name}/underlay.png"
    height_file = f"{map_name}/height.png"
    flag_file = f"{map_name}/flag.png"

    write_to_img(overlay_file, overlay, num_tile)
    write_to_img(overlay_shape_file, overlay_shape, num_tile)
    write_to_img(overlay_rotation_file, overlay_rotation, num_tile)
    write_to_img(underlay_file, underlay, num_tile)
    write_to_img(height_file, height, num_tile)
    write_to_img(flag_file, flag, num_tile)


def write_to_img(filename: str, data: np.ndarray, num_tile: int) -> None:
    im = Image.new('L', (num_tile, num_tile))
    pix = im.load()
    for y in range(num_tile):
        for x in range(num_tile):
            pix[x, y] = int(data[x, y])

    im.save(filename)


if __name__ == "__main__":
    args = parser.parse_args()
    map_name = args.map_name
    main(map_name)
