#!/bin/python
from packet_filter import *
from compute_metrics import *


# import for csv writing
import csv


def cvswriter (filename, data):
    nodenumer = filename[3]
    cvsfilename = f"Node{nodenumer}_Filtered.csv"
    count = 0
    header = [ "Node", "Category", "Metric", "Value"]
    with open(cvsfilename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        #itterate over list of computed metrics
        for metric, value  in data.items():
            #reset/create blank addable row
            addrow = [cvsfilename[3]]
            # add category tag by count
            count +=1
            if count < 8:
                #add data size metric tag
                addrow.append("Size")
                addrow.append(f"{metric}")
                addrow.append(f"{value}")
            elif 8 < count < 12:
                #add time metric tag
                addrow.append("Time")
                addrow.append(f"{metric}")
                addrow.append(f"{value}")
            else:
                #add distance metric
                addrow.append("Distance")
                addrow.append(f"{metric}")
                addrow.append(f"{value}")
            writer.writerow(addrow)


def main ():

    print(f"Processing data")
    nodenumer = 0
    while nodenumer < 4:
        nodenumer += 1
        unfiltered_filename = f"Node{nodenumer}.txt"
        filtered = filter_file(unfiltered_filename)
        data_computed = compute(filtered)
        cvswriter(unfiltered_filename, data_computed)
    print("data computed")


if __name__ == "__main__":
    main()