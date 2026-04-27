try:
    import multiprocessing as mp
    import numpy as np
    from . import perimeter
except Exception:
    pass

def mesh_to_plane(mesh, bounding_box, parallel):
    pass

def paint_z_plane(mesh, height, plane_shape):
    pass

def linear_interpolation(p1, p2, distance):
    pass

def triangle_to_intersecting_points(triangle, height):
    pass

def where_line_crosses_z(p1, p2, z):
    pass

def calculate_mesh_limits(meshes):
    pass

def calculate_scale_and_shift(mesh_min, mesh_max, resolution, voxel_size):
    pass

def scale_and_shift_mesh(mesh, scale, shift):
    pass

def generate_tri_events(mesh):
    pass
