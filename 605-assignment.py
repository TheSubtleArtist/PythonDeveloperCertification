# Assignment 1:

import sys
import os
import re

# Expected Output:
# {"word": count, "word": colunt}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <directory path> <comma separated list of words>")

        sys.exit(1)

    directory_containing_files = 'assets/' #sys.argv[1]
    words_to_aggregate = "Scene", "house" # sys.argv[2:]
    words_and_counts = {}

    for word in words_to_aggregate:
        count = 0
        # os.walk
        # Generate the file names in a directory tree by walking the tree either top-down or bottom-up. 
        # For each directory in the tree rooted at directory top (including top itself), it yields a 3-tuple (dirpath, dirnames, filenames).
        for path, folder_names, file_names in os.walk(directory_containing_files):
            for file_name in file_names:
                # create absolute path to file
                file = os.path.join(path, file_name)
                # open file in read mode
                with open(file, "r") as a_file:
                    for line in a_file:
                        # search each line in the file for each word submitted by user. Searches the entire file for one word at a time
                        if re.search(word, line):
                            word_list = re.findall(word, line)
                            # count the number of appearances of the word being currently searched
                            count += len(word_list)
        # Update the dictionary with 'word' as the key and 'count' as the value
        words_and_counts[word] = count 



    print(words_and_counts)















































