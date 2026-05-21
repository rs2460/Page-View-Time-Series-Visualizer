import matplotlib
matplotlib.use('Agg')
import time_series_visualizer
from unittest import main

time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()
print("Charts saved: line_plot.png, bar_plot.png, box_plot.png")

main(module='test_module', exit=False, verbosity=2)
