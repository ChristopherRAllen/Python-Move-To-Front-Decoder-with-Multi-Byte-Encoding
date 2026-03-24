#!/bin/bash

# Directory where test .mtf and reference output files are located
test_dir="$HOME/SENG265/coursework/a4/tests"

echo "Running MTF encode tests..."

# Loop through all .mtf files in the test directory
for txt_file in "$test_dir"/*.txt; do
    # Extract the base filename (e.g., test01 from test01.txt)
    base_name=$(basename "$txt_file" .txt)
    
    if [[ "$base_name" =~ ^test0[0-9]$ || "$base_name" == "test10" || "$base_name" =~ ^test[0-9][0-9]_NEW$ ]]; then #skips tests 1-10 and new
        continue
    fi

    # Run the decoder to produce output .mtf file
    ./encode.py "$txt_file"
    
    # Compare completed new outputs with tests example (OG-test00.mtf)
    if diff <(hexdump -C "$test_dir/${base_name}.mtf") <(hexdump -C "$test_dir/${base_name}_NEW.mtf") > /dev/null; then
        echo "[Passed Test] encode $base_name"
        echo
    else
        echo "[Faild Test] encode $base_name"
        #show diff info to help debug
        diff <(hexdump -C "$test_dir/${base_name}.mtf") <(hexdump -C "$test_dir/${base_name}_NEW.mtf")
        echo
    fi
done




