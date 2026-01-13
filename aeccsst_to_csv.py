#!/usr/bin/env python

"""
Filename: aeccsst_to_csv.py
Author: Jared Russell
Date: 2025-12-30
Version: 0.0.1

Description:
    This script converts an AeccSST file to a CSV file for use in HydroCAD. It is intended to be run from the command line. It will prompt the user to select an AeccSST file and then convert the file to a CSV file. The CSV file will have the same name as the AeccSST file, but with a .csv extension. The CSV file will be saved in the same directory as the AeccSST file.
"""

import csv
import os
import sys

import tkinter as tk
from tkinter import filedialog 


def main():
    root = tk.Tk()
    root.withdraw()  # Hide the root window
    infile = filedialog.askopenfilename(title="Select an AeccSST file", 
                                        filetypes=[("AeccSST files", ".AeccSST")])
    if not infile:
        sys.exit("\033[93mMessage: No file selected.\033[0m\n")
    convert_aeccsst_to_csv(infile)
    root.destroy()


def convert_aeccsst_to_csv(infile):

    outfile = os.path.splitext(infile)[0] + ".csv"
    
    # Define headers based on the format Stage Storage Table in Civil 3D
    headers = [
        "Contour Elevation (ft)", 
        "Contour Area (sq-ft)", 
        "Incremental Depth (ft)",
        "Avg. End Area Incremental Volume (cu-ft)",
        "Avg. End Area Cumulative Volume (cu-ft)", 
        "Conic Incremental Volume (cu-ft)", 
        "Conic Cumulative Volume (cu-ft)"
    ]

    with open(infile, 'r') as f, open(outfile, 'w', newline='') as of:
        writer = csv.writer(of)
        writer.writerow(headers)

        lines = f.readlines()
        
        # Strip whitespace
        lines = [line.strip() for line in lines]
        
        # Start at line 4 (skip first 3 lines)
        data_lines = lines[3:]
        
        # Process in chunks of 7 based on the format of the .AeccSST file
        chunk_size = 7
        for i in range(0, len(data_lines), chunk_size):
            chunk = data_lines[i:i + chunk_size]
            
            # If we have a full chunk (or close to it, handle leftovers if file is malformed, but assume correct structure)
            if chunk:
                # Ensure we write exactly what we found, padding empty if end of file is weird (though it should be multiple of 7)
                writer.writerow(chunk)

    print(f"\033[92mSuccessfully converted '{infile}' to '{outfile}'\033[0m\n")


if __name__ == "__main__":
    main()