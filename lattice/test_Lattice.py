import unittest
import numpy
from .Lattice import Lattice_processor

class Test_Lattice (unittest.TestCase):
    def test_peak (self):
        wall_thickness = numpy.array([2, 3, 10, 6, 3, 7, 3, 2])
        voxel_count = numpy.array([2, 3, 10, 6, 3, 7, 3, 2])
        test1 = Lattice_processor (wall_thickness, voxel_count)
        index, peak = test1.find_peak(0, len(voxel_count))
        self.assertEqual (index, 2)
        self.assertEqual (peak, 10)

    def test_peaks (self):
        wall_thickness = numpy.array([2, 3, 10, 6, 3, 7, 3, 2])
        voxel_count = numpy.array([2, 3, 10, 6, 3, 7, 3, 2])
        test2 = Lattice_processor (wall_thickness, voxel_count)
        index1, index2 = test2.find_peaks()
        self.assertEqual (index1, 2)
        self.assertEqual (index2, 5)

    def test_first_peak_lower (self):
        wall_thickness = numpy.array([2, 3, 7, 6, 3, 10, 3, 2])
        voxel_count = numpy.array([2, 3, 7, 6, 3, 10, 3, 2])
        test2 = Lattice_processor (wall_thickness, voxel_count)
        index1, index2 = test2.find_peaks()
        self.assertEqual (index1, 2)
        self.assertEqual (index2, 5)