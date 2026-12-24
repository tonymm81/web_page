#!/bin/bash

# Step 1: Get the list of Node.js packages
npm list --depth=0 > node_modules.txt

# Step 2: Run the Python script to identify 2-week-old packages
cutoff_date=$(date -d "2 weeks ago" +%Y-%m-%d)
outdated_packages=$(python3 pick_version_by_age.py "$cutoff_date" < node_modules.txt)

# Step 3: Update packages
for package in $outdated_packages; do
    npm install $package
done

# Clean up
rm node_modules.txt
