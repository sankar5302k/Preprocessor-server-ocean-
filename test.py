from netCDF4 import Dataset

def inspect_netcdf(file_path):
    # Open the NetCDF file
    nc_file = Dataset(file_path, mode='r')

    print("\n--- NetCDF File Info ---")
    print(nc_file)

    # List dimensions
    print("\n--- Dimensions ---")
    for dim_name, dim in nc_file.dimensions.items():
        print(f"{dim_name}: size={len(dim)}")

    # List variables
    print("\n--- Variables ---")
    for var_name, var in nc_file.variables.items():
        dims = var.dimensions
        shape = var.shape
        dtype = var.dtype
        print(f"{var_name}: dtype={dtype}, dimensions={dims}, shape={shape}")

    # Close file
    nc_file.close()


# Example usage
if __name__ == "__main__":
    file_path = "output_reconstructed.nc"  # Replace with your NetCDF file path
    inspect_netcdf(file_path)
