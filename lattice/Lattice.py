import numpy
from utils.datafile import Datafile
from utils.Plot import Plotter

class Lattice_data: 
    def __init__ (self:Lattice_data, data: Datafile, title:str):
        self.title = title
        self.wall_thickness = data.get_column_data ("Wall thickness")
        self.voxel_count = data.get_column_data ("Voxel count")
        mask = ~numpy.isnan (self.wall_thickness) & ~numpy.isnan (self.voxel_count)
        self.wall_thickness = self.wall_thickness[mask]
        self.voxel_count = self.voxel_count[mask]
        self.processor = Lattice_processor(self.wall_thickness, self.voxel_count)

    def plot_histogram (self: Lattice_data):
        self.ligament_peak_index, self.node_peak_index = self.processor.find_peaks()
        self.processor.Mean_Wall_Thickness()
        Ligament_Peak = self.wall_thickness[self.ligament_peak_index]
        Node_Peak = self.wall_thickness[self.node_peak_index]
        Mid_Point = self.wall_thickness[self.processor.centre_index]
        Data_cut_off = self.wall_thickness[self.processor.data_cut_off_index]
        data_sets_wall_thickness = self.wall_thickness[self.processor.data_cut_off_index: ]
        data_sets_voxel_count = self.voxel_count[self.processor.data_cut_off_index: ]

        self.plot = Plotter(1000, 500, self.title)
        self.plot.plot_histogram(data_sets_wall_thickness, data_sets_voxel_count, None, None)
        Mean_Ligament_Label = f'Mean Ligament Thickness {self.processor.Ligament_Wall_Thickness: .3f}'
        Mean_Node_Label = f'Mean Node Thickness {self.processor.Node_Wall_Thickness: .3f}'
        self.plot.plot_peaks(Ligament_Peak, 0, self.voxel_count.max(), 'y', f'Ligament Peak {Ligament_Peak: .3f} \n {Mean_Ligament_Label}', '-')
        self.plot.plot_peaks(Node_Peak, 0, self.voxel_count.max(), 'g', f'Node Peak {Node_Peak: .3f} \n {Mean_Node_Label}', '-')
        self.plot.plot_peaks(Mid_Point, 0, self.voxel_count.max(), 'r', f'Mid Point {Mid_Point: .3f}', '--')
        self.plot.plot_peaks(Data_cut_off, 0, self.voxel_count.max(), 'r', f'Data Cut Off {Data_cut_off: .3f}', '--')
        

    def save (self, filename):
        self.plot.save(filename)
        self.plot.display()

class Lattice_processor:
    def __init__(self, wall_thickness, voxel_count):
        self.wall_thickness = wall_thickness
        self.voxel_count = voxel_count 

    def find_peak (self, start_index: int, end_index:int):
        peak = 0
        index = 0
        for i in range (start_index, end_index):
            if self.voxel_count[i] > peak:
                peak = self.voxel_count[i]
                index = i 
        return (index,peak)

    def find_peaks (self):
        offset = int(len(self.voxel_count)/10)+1
        self.ligament_peak_index, _ = self.find_peak(0, len(self.voxel_count))
        self.node_peak_index, peak2 = self.find_peak (self.ligament_peak_index +offset, len(self.voxel_count))
        index3, peak3 = self.find_peak (0, self.ligament_peak_index - offset)
        if peak3 > peak2: 
            self.node_peak_index = self.ligament_peak_index
            self.ligament_peak_index = index3
        self.centre_index = int((self.ligament_peak_index + self.node_peak_index)/2)
        self.data_cut_off_index = self.ligament_peak_index*2-self.centre_index   
        return (self.ligament_peak_index, self.node_peak_index)

    def Mean_Wall_Thickness (self):
        self.Ligament_Wall_Thickness = numpy.mean(self.wall_thickness[self.data_cut_off_index: self.centre_index])
        self.Node_Wall_Thickness = numpy.mean(self.wall_thickness [self.centre_index: ])

