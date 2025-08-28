import xarray as xr
import numpy as np

# === Step 1: Open u and v files ===
u_ds = xr.open_dataset("2025-08-26-00.2025-08-31-00.u.nc")  # Replace with actual file path
v_ds = xr.open_dataset("2025-08-26-00.2025-08-31-00.v.nc")  # Replace with actual file path

# === Step 2: Extract u and v DataArrays ===
u = u_ds['u']
v = v_ds['v']

# === Step 3: Merge into single dataset ===
uv_ds = xr.Dataset()

# === Step 4: Compute magnitude and direction ===
uv_mag = np.sqrt(u**2 + v**2)
uv_dir = (np.arctan2(v, u) * 180 / np.pi) % 360  # Direction in degrees

# Add to dataset
uv_ds['u:v-mag'] = uv_mag
uv_ds['u:v-dir'] = uv_dir


# === Step 6: Save to new NetCDF (optional) ===
uv_ds.to_netcdf("uv_merged.nc")

print("Merge Complete.")
