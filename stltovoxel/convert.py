try:
    import glob
    import os
    import numpy as np
    from PIL import Image, ImageOps
    from stl import mesh
    from . import slice
except Exception:
    pass

def convert_mesh(mesh, resolution=100, voxel_size=None, parallel=True):
    pass

def convert_meshes(meshes, resolution=100, voxel_size=None, parallel=True):
    pass

def convert_file(input_file_path, output_file_path, resolution=100, voxel_size=None, pad=1, parallel=False):
    pass

def convert_files(input_file_paths, output_file_path, colors=[(255, 255, 255)], resolution=100, voxel_size=None, pad=1, parallel=False):
    pass

def export_pngs(voxels, output_file_path, colors):
    pass

def export_xyz(voxels, output_file_path, scale, shift):
    pass

def export_npy(voxels, output_file_path, scale, shift):
    pass

def _get_transformed_points(voxels, scale, shift):
    pass
