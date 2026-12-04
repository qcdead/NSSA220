#!/bin/python

from filter_packets import *
from packet_parser import *
from compute_metrics import *

# imports here only for random data, remove in your code
import random
import string

# import for csv writing
import csv
import os


def cvswriter (filename, data):
    cvsfilename = f"{filename}.cvs"
    count = 0
    header = [ "Node, Category, Metric, Value"]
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


def main():
    all_data = [random.choices(string.ascii_uppercase, k=15) for _ in range(4)]

    for i, data in enumerate(all_data):
        print(f"Processing {data}")
        filtered_filename = filter(data, f"data_{random.randint(1, 9999):04d}")
        print(f"{filtered_filename=}")
        data_parsed = parse(filtered_filename)
        # print(f"{data_parsed=}")
        data_computed = compute(data_parsed)
        cvswriter(filtered_filename, data_computed)
        # print(f"{data_computed=}")
        # print(f"Results of processing {data}:")
        # print(f"{data_computed}")
        print()


if __name__ == "__main__":
    main()
