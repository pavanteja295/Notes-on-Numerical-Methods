#!/usr/bin/env python3
"""
Simple mesh visualization for Jupyter notebooks.
This version creates a single, clean visualization of the L-shaped mesh.
"""

import numpy as np
import pyvista as pv

# --- Define the L-shaped mesh ---
points = np.array([
    [0.0, 0.0],  # 0
    [1.0, 0.0],  # 1
    [2.0, 0.0],  # 2
    [0.0, 1.0],  # 3
    [1.0, 1.0],  # 4  (center, will be source phi_4)
    [2.0, 1.0],  # 5
    [0.0, 2.0],  # 6
    [1.0, 2.0],  # 7
])

triangles = np.array([
    [0,1,4],  # T0
    [0,4,3],  # T1
    [1,2,5],  # T2
    [1,5,4],  # T3
    [3,4,7],  # T4
    [3,7,6],  # T5
], dtype=int)

def create_mesh_visualization():
    """Create a clean visualization of the L-shaped mesh."""
    
    # Convert 2D points to 3D for PyVista
    points_3d = np.zeros((points.shape[0], 3))
    points_3d[:, :2] = points
    
    # Create PyVista triangular mesh
    cells = []
    for tri in triangles:
        cells.extend([3, tri[0], tri[1], tri[2]])
    
    mesh = pv.UnstructuredGrid(cells, [pv.CellType.TRIANGLE] * len(triangles), points_3d)
    
    # Create plotter
    pl = pv.Plotter(window_size=[900, 700])
    
    # Add mesh with nice styling
    pl.add_mesh(mesh, color="lightblue", show_edges=True, edge_color="navy", 
               line_width=2.0, opacity=0.8)
    
    # Add node labels
    for i, point in enumerate(points):
        pl.add_point_labels([point[0], point[1], 0], ["N{}".format(i)], 
                           point_size=10, font_size=12, text_color="red",
                           shape_color="yellow", shape_opacity=0.9)
    
    # Add triangle labels at centroids
    for i, tri in enumerate(triangles):
        centroid = np.mean(points[tri], axis=0)
        pl.add_point_labels([centroid[0], centroid[1], 0], ["T{}".format(i)], 
                           point_size=8, font_size=10, text_color="darkblue",
                           shape_color="white", shape_opacity=0.8)
    
    # Set 2D view and styling
    pl.view_xy()
    pl.add_text("L-shaped Domain Mesh", position='upper_edge', font_size=16, color='black')
    
    # Add mesh info
    info = "Nodes: {} | Elements: {}".format(len(points), len(triangles))
    pl.add_text(info, position='lower_right', font_size=10, color='black')
    
    # Show coordinate axes
    pl.show_axes()
    
    return pl, mesh

if __name__ == "__main__":
    print("Creating L-shaped mesh visualization...")
    pl, mesh = create_mesh_visualization()
    pl.show()
    print("Visualization complete!")
