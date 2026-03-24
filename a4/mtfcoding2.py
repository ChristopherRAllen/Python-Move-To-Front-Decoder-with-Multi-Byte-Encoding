#!/usr/bin/python3 

import os
import sys
import re

MAGIC_NUMBER_1 = chr(0xBA) + chr(0x5E) + chr(0xBA) + chr(0x11)
MAGIC_NUMBER_2 = chr(0xBA) + chr(0x5E) + chr(0xBA) + chr(0x12)


def encode(input_name):
    (base_name, _, _) = input_name.rpartition(".")
    output_name = base_name + "_NEW"  + "." + "mtf"
    word_list = []
    
    if not os.path.exists(input_name):
        print(f"File {input_name} does not exist")
        return

    with open(input_name, "r", encoding="utf-8") as infile:
        lines = infile.read()
        words = re.findall(r'\S+|\n', lines) #Seperates the lines by whitespaces and by a newline character to create words
        
    with open(output_name, "wb") as outfile:
        outfile.write(MAGIC_NUMBER_2.encode("latin1"))#encodes a string into bytes

        for word in words:
            if word == "\n":
                outfile.write(b'\n')
                continue

            new = True
            if word in word_list:
                code = word_list.index(word) +1 #Code starts at 1 so if it was the first word it would be 0 + 1 
                word_list.pop(code-1)
                word_list.insert(0, word) #Inserts to front of list
                new = False

            else:
                code = len(word_list)+1
                word_list.insert(0,word)
                
            if code < 121:
                outfile.write(bytes([code+ 128]))
            elif code < 376:
                outfile.write(bytes([121 + 128, code - 121]))
            else:
                outfile.write(bytes([(122 + 128), (code - 376)//256, ((code - 376) % 256)]))

            if new: #If its a new word it adds it beside the code so that decode is able to reverence later
                 outfile.write(word.encode("utf-8"))
                 
    print("HONEY?! I'M HOME!! " + output_name)


def decode(input_name):
    (base_name, _, _) = input_name.rpartition(".")
    output_name = base_name +"_NEW" + "." + "txt"
    word_list = []

    if not os.path.exists(input_name):
        print(f"File {input_name} does not exist")
        return

    with open(input_name, "rb") as infile:
        magic = infile.read(4)
        if magic == MAGIC_NUMBER_1.encode("latin1"):
            mode = 1 
        elif magic == MAGIC_NUMBER_2.encode("latin1"):
            mode = 2
        else:
            print("Magic number not found")
            return
        
        with open(output_name, "w", encoding="utf-8") as outfile:
            first_word = True #First word is thr first word on the line its writing to

            while True:
                byte = infile.read(1) #Reads the lines byte by byte
                if not byte:
                    break

                val = byte[0]

                if val == 10:  # newline
                    outfile.write('\n')
                    first_word = True
                    continue

                if mode == 1: #Magic number 1
                    index = val - 129
                    if index == len(word_list):
                        word_bytes = bytearray()
                        while True:
                            char = infile.peek(1)[:1]
                            if not char or char == b'\n' or char[0] >= 128:
                                break
                            word_bytes.append(ord(infile.read(1))) #Conveterts any character to unicode value
                        word = word_bytes.decode("utf-8")
                        word_list.insert(0, word) #Inserts to front of list
                    elif 0 <= index < len(word_list):
                        word = word_list.pop(index)
                        word_list.insert(0, word)
                    else:
                        print(f"Invalid index {index} for word_list of size {len(word_list)}")
                        return

                elif mode == 2: #Magic number 2
                    code_byte = val

                    if code_byte < 249:
                        index = code_byte - 128
                    elif code_byte == 249:
                        index = 121 + infile.read(1)[0]
                    elif code_byte == 250:
                        b1 = infile.read(1)[0]
                        b2 = infile.read(1)[0]
                        index = 376 + b1 * 256 + b2
                    else:
                        print(f"Invalid code byte: {code_byte}")
                        return

                    # Makes sure index is inbounds
                    if index < 1 or index > len(word_list) + 1:
                        print(f"Index {index} out of bounds for word list size {len(word_list)}")
                        return

                    if index == len(word_list) + 1:
                        # If its a new word
                        word_bytes = bytearray()
                        while True:
                            char = infile.peek(1)[:1]
                            if not char or char == b'\n' or char[0] >= 128:
                                break
                            word_bytes.append(ord(infile.read(1)))
                        word = word_bytes.decode("utf-8")
                    else:
                        word = word_list.pop(index - 1)#Becuase code starts at 1 it needs to index -1 to get all the values

                    word_list.insert(0, word)#Moves word to front

                # Adds space characters
                if not first_word:
                    outfile.write(" ")
                else:
                    first_word = False

                outfile.write(word)




    print("HONEY?! I'M HOME!! " + output_name)


