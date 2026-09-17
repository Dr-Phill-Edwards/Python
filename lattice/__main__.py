from utils.usage import Usage
import sys
from utils.datafile import Datafile
from .Lattice import Lattice_data

Usage(2, 'file')
file = sys.argv[1]
try: 
    data = Datafile(file)
except FileNotFoundError:
    print(f'file {file} not found')
    exit(1)
lattice = Lattice_data(data, file[:-4])

lattice.plot_histogram()

lattice.save ("Lattice_20.png")
