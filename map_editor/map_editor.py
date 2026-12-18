import argsparse
import matplotlib.pyplot as plt

parser = argsparse.ArgumentParser(prog='2004scape')
parser.add_argument('filename')

def main() -> None:
    tilemap = {0: "u48", 20: "u72", 40: "u55"}
    # wall = o42 ?
    num_tile = 64



    heightmap = 0
    tilemap = 0




if __name__ == "__main__":
    args = parser.parse_args()
    main()
