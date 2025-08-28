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

# === Step 4: Compute direction ===
uv_dir = (np.atan2(v, u) * 180 / np.pi) % 360  # Direction in degrees

# Add to dataset
uv_ds['u:v-dir'] = uv_dir

# === Step 5: Save to new NetCDF (optional) ===
uv_ds.to_netcdf("uv_merged.nc")

print("✅ Merged u and v into 'uv_merged.nc'.")
