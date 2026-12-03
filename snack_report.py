# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 21:56:22 2026

@author: chris
"""


rows = []
sold = {}
kinds = {}

try:
    with open("snacks.txt", "r") as file:

        for line in file:
            fields = line.strip().split(",")

            name = fields[0]
            snack = fields[1]

            try:
                amount = int(fields[2])
            except ValueError:
                continue

            # Store valid row
            rows.append([name, snack, amount])

            # Build sold dictionary
            sold[name] = amount

            # Build kinds dictionary
            if snack not in kinds:
                kinds[snack] = []

            kinds[snack].append(name)

    # Print results
    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds["chips"]))

    # Create big.txt
    with open("big.txt", "w") as output:

        for row in rows:
            if row[2] >= 3:
                output.write(row[0] + "\n")

except FileNotFoundError:
    print("File not found.")
