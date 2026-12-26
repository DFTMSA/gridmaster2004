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

    read_map_info(filename, num_tile)
    # read_loc_info(filename)


# def read_loc_info(filename: str) -> None:
#     num_tile = 64
#
#     with open(filename, "r") as file:
#         lines = file.readlines()
#
#     lines = [line.replace("\n", "") for line in lines]
#     start = -1
#     end = -1
#     for lineno, line in enumerate(lines):
#         if line == "==== LOC ====":
#             start = lineno + 1
#         if line == "":
#             if start != -1:
#                 end = lineno
#                 break
#
#
#
#     loc_info = lines[start:end]
#     loc = np.zeros(shape=(num_tile, num_tile), dtype=np.int16)
#     for line in loc_info:
#         parts = line.split(":")
#         tile_id = parts[0].split()
#         level = int(tile_id[0])
#         if level > 0:
#             break
#         x = int(tile_id[1])
#         y = int(tile_id[2])
#
#         tile_vars = parts[1].split()
#         loc[x, y] = tile_vars[0]
#         if loc[x, y] != 1502:
#             loc[x, y] = 0
#         else:
#             loc[x, y] = 255
#
#     write_to_img("demon_ruins/loc.png", loc, num_tile)

    # locs = []
    # for line in loc_info:
    #     parts = line.split(":")
    #     loc = int(parts[1].split()[0])
    #     if loc not in locs:
    #         locs.append(loc)
    #
    # locs.sort()
    #
    # df = pd.read_csv("../content/pack/loc.pack", index_col=0, sep="=", header=None)
    # for loc in locs:
    #     print(df.loc[loc, 1])





def read_map_info(filename: str, num_tile: int) -> None:
    out_dir = map_name
    if not os.path.isdir(out_dir):
        os.mkdir(out_dir)

    overlay = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)
    overlay_shape = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)
    overlay_rotation = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)
    underlay = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)
    height = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)
    flag = np.zeros(shape=(num_tile, num_tile, 4), dtype=np.int16)

    with open(filename, "r") as file:
        lines = file.readlines()

    del(lines[0])
    for line in lines:
        if line == "\n":
            break
        line = line.replace("\n", "")
        parts = line.split(":")

        tile_id = parts[0].split()

        level = int(tile_id[0])

        x = int(tile_id[1])
        y = int(tile_id[2])

        tile_vars = parts[1].split()
        for tile_var in tile_vars:
            if tile_var[0] == "h":
                height[y, x, level] = int(tile_var[1:])

            if tile_var[0] == "o":
                items = tile_var.split(";")
                overlay[y, x, level] = int(items[0][1:])
                if len(items) >= 2:
                    overlay_shape[y, x, level] = int(items[1])
                if len(items) == 3:
                    overlay_rotation[y, x, level] = int(items[2])

            if tile_var[0] == "f":
                flag[y, x, level] = int(tile_var[1:])

            if tile_var[0] == "u":
                underlay[y, x, level] = int(tile_var[1:])


    overlay_file = f"{map_name}/overlay"
    overlay_shape_file = f"{map_name}/overlay_shape"
    overlay_rotation_file = f"{map_name}/overlay_rotation"
    underlay_file = f"{map_name}/underlay"
    height_file = f"{map_name}/height"
    flag_file = f"{map_name}/flag"

    write_to_img(overlay_file, overlay, num_tile)
    write_to_img(overlay_shape_file, overlay_shape, num_tile)
    write_to_img(overlay_rotation_file, overlay_rotation, num_tile)
    write_to_img(underlay_file, underlay, num_tile)
    write_to_img(height_file, height, num_tile)
    write_to_img(flag_file, flag, num_tile)


def write_to_img(filename: str, data: np.ndarray, num_tile: int) -> None:
    for level in range(4):
        im = Image.new('L', (num_tile, num_tile))
        pix = im.load()
        for x in range(num_tile):
            for y in range(num_tile):
                pix[x, num_tile-1-y] = int(data[y, x, level])
        im.save(f"{filename}_{level}.png")


if __name__ == "__main__":
    args = parser.parse_args()
    map_name = args.map_name
    main(map_name)
