import os

def merge_epw_files(input_folder, output_filename):
    # Get a list of all .epw files in the directory
    epw_files = [f for f in os.listdir(input_folder) if f.endswith('.epw')]
    epw_files.sort()  # Sort to ensure chronological order if named accordingly

    if not epw_files:
        print("No .epw files found in the directory.")
        return

    with open(output_filename, 'w') as outfile:
        for i, filename in enumerate(epw_files):
            file_path = os.path.join(input_folder, filename)
            
            with open(file_path, 'r') as infile:
                lines = infile.readlines()
                
                if i == 0:
                    # For the first file, write EVERYTHING (Header + Data)
                    outfile.writelines(lines)
                    print(f"Starting with: {filename} (Header preserved)")
                else:
                    # For subsequent files, skip the first 8 lines (Header)
                    # and write only the data rows
                    outfile.writelines(lines[8:])
                    print(f"Appending data from: {filename}")

    print(f"\nSuccessfully merged {len(epw_files)} files into: {output_filename}")

# Configuration
folder_path = r"D:\weather-analysis\test\epw-merger\epw-files-chorn-order"  # Path to your folder containing .epw files
output_name = "merged_filtered-weather-almariyah-2015-2025.epw"

merge_epw_files(folder_path, output_name)