import unittest
import medical_data_visualizer

class MedicalDataVisualizerTestCase(unittest.TestCase):
    def test_cat_plot(self):
        fig = medical_data_visualizer.draw_cat_plot()
        self.assertTrue(fig)

    def test_heat_map(self):
        fig = medical_data_visualizer.draw_heat_map()
        self.assertTrue(fig)

if __name__ == "__main__":
    unittest.main()
