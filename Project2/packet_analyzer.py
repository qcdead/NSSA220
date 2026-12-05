#!/bin/python
from compute_metrics import *
from filter_packets import *
from packet_parser import *


# import for csv writing
import csv


def csvwriter_individual (filename, data):
    nodenumer = filename[13]
    cvsfilename = f"Node{nodenumer}_Output.csv"
    count = 0
    header = [ "Node", "Category", "Metric", "Value"]
    with open(cvsfilename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        #to make sure its actually running:
        print(f"proccessing {cvsfilename}...")
        #itterate over list of computed metrics
        for metric, value  in data.items():
            #reset/create blank addable row
            addrow = [cvsfilename[4]]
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

def csvwriter_combined (nodenumer, data):
    cvsfilename = f"Node_Output.csv"
    count = 0
    header = [ "Node", "Category", "Metric", "Value"]
    with open(cvsfilename, mode="a", newline="") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(header)
        #to make sure its actually running:
        print(f"proccessing {cvsfilename}...")
        #itterate over list of computed metrics
        for metric, value  in data.items():
            #reset/create blank addable row
            addrow = [nodenumer]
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
        unfiltered_filename = f"Captures/Node{nodenumer}.txt"
        filtered = filter_file(unfiltered_filename)
        if nodenumer == 1:
            data_computed = compute(filtered, "192.168.100.1")
        elif nodenumer == 2:
            data_computed = compute(filtered, "192.168.100.2")
        elif nodenumer == 3:
            data_computed = compute(filtered, "192.168.200.1")
        elif nodenumer == 4:
            data_computed = compute(filtered, "192.168.200.2")
        csvwriter_individual(unfiltered_filename, data_computed)
        csvwriter_combined(nodenumer, data_computed) 
        # note for the two writers: conflicting instructions on whether or not it had to be sepearte or combined, so both are present
    print("data computed")


if __name__ == "__main__":
    main()