# main.py
from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Run both plots
if __name__ == "__main__":
    draw_cat_plot()
    draw_heat_map()
    print("All tests passed (if no errors shown).")
