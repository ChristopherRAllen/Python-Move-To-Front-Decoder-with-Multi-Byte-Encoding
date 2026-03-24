#!/bin/bash

# Directory where test .mtf and reference output files are located
test_dir="$HOME/SENG265/coursework/a4/tests"

echo "Running MTF decode tests..."

# Loop through all .mtf files in the test directory
for mtf_file in "$test_dir"/*.mtf; do
    # Extract the base filename (e.g., test01 from test01.mtf)
    base_name=$(basename "$mtf_file" .mtf)
    if [[ "$base_name" =~ ^test[0-9][0-9]_NEW$ ]]; then #skips new tests
        continue
    fi


    # Run the decoder to produce output .txt file
    ./decode.py "$mtf_file"

    # Compare co`mpleted new outputs with tests example (OG-test00.txt)
    if diff "$test_dir/${base_name}.txt" "$test_dir/${base_name}_NEW.txt" > /dev/null; then
        echo "[Passed Test] $base_name"
        echo
    else
        echo "[Failed Test] $base_name"
        # Show diff if the test failed (for debugging)
        diff "$test_dir/${base_name}.txt" "$test_dir/${base_name}_NEW.txt"
        echo
    fi
done




