import sys
import os
import uuid

from lib.color import hex_to_rgba

def make_folder(directory_path):
  try:
    # Create the directory, including any necessary parent directories
    # and don't raise an error if the directory already exists
    os.makedirs(directory_path)
    print(f"Directory '{directory_path}' created successfully")
  except OSError as e:
    # Handle other potential OS errors (e.g., permission issues, invalid path)
    print(f"Error creating directory '{directory_path}': {e}")
    sys.exit(1)

def export_mat(mtl_filename, surface, color_hex):
  r, g, b = hex_to_rgba(color_hex)
  # Write MTL file
  with open(mtl_filename, 'w') as mtl_file:
      mtl_file.write(f"# Material for {surface}\n")
      mtl_file.write(f"newmtl {surface}_material\n")
      mtl_file.write(f"Kd {r:.6f} {g:.6f} {b:.6f}\n")  # Diffuse color
      mtl_file.write(f"Ka {r*0.3:.6f} {g*0.3:.6f} {b*0.3:.6f}\n")  # Ambient
      mtl_file.write(f"Ks 0.1 0.1 0.1\n")  # Specular
      mtl_file.write(f"Ns 10.0\n")  # Shininess
      mtl_file.write(f"d 1.0\n")  # Transparency

def export_obj(obj_filename, surface, mesh):
  # Write OBJ file
  with open(obj_filename, 'w') as obj_file:
      obj_file.write(f"# {surface} mesh\n")
      obj_file.write(f"mtllib {os.path.basename(obj_filename)}\n")
      obj_file.write(f"o {surface}\n")
      obj_file.write(f"usemtl {surface}_material\n\n")
      
      # Write vertices
      for vertex in mesh.vertices:
        obj_file.write(f"v {vertex[0]:.6f} {vertex[1]:.6f} {vertex[2]:.6f}\n")
      
      # Write UV coordinates (texture coordinates)
      # Generate UVs based on XZ coordinates (Y is height, not used for UVs)
      # Find bounds for normalization
      if len(mesh.vertices) > 0:
        x_coords = mesh.vertices[:, 0]
        z_coords = mesh.vertices[:, 2]
        x_min, x_max = x_coords.min(), x_coords.max()
        z_min, z_max = z_coords.min(), z_coords.max()
        x_range = x_max - x_min if x_max != x_min else 1.0
        z_range = z_max - z_min if z_max != z_min else 1.0
        
        obj_file.write("\n")
        for vertex in mesh.vertices:
          # Normalize X and Z coordinates to 0-1 range for UV mapping
          u = (vertex[0] - x_min) / x_range
          v = (vertex[2] - z_min) / z_range
          obj_file.write(f"vt {u:.6f} {v:.6f}\n")
      
      # Write faces with UV indices
      obj_file.write("\n")
      for face in mesh.faces:
        # OBJ uses 1-based indexing
        # Format: f v1/vt1 v2/vt2 v3/vt3
        f1 = face[0] + 1
        f2 = face[1] + 1
        f3 = face[2] + 1
        obj_file.write(f"f {f1}/{f1} {f2}/{f2} {f3}/{f3}\n")
