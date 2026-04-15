# Mini Tool: Simple Network & File Utility (Beginner Cybersecurity Tool)

import os
import subprocess


# function for check the existence of file + its size

def check_file(path):
    if not os.path.exists(path):                 # exist() function is used to know whether the given file is exist or not
        return "File does not exist!"
    if os.path.getsize(path) == 0:                  # .getsize() function is used to know the size of given file
        return "File is empty"
    return "File exist and have data!"
    

# function to count total lines and total words if file if not empty

def count_lines_words(path):
    lines = 0
    words = 0

    with open(path,"r") as f:
        for line in f:
            lines += 1
            words += len(line.split())   # it take single line of text and convert it into separate words which store in a list so in this case "len" tell how many individual words in a list which made up of a line

    return lines, words


# function to clean wordlist

def clean(word):
    return word.strip().lower()         # it remove the spaces and new line characters and convert word into lowercase

def clean_wordlist(input_file,output_file):
    with open(input_file,"r") as f:
        words = f.readlines()
    
    with open(output_file,"w") as f:
        for word in words:
            cleaned = clean(word)       # clean function run for every word which remove spaces, new line characters and lower case the word
            # if a line is empty or contain just space then clean function make it empty string and in python an empty string is consider "false" so the if statement says: "If this is empty, do nothing Just throw it away"
            if cleaned:
                f.write(cleaned + "\n")  


# function to ping a host

def ping_host(ip):
    result = subprocess.run(
        f"ping -n 1 {ip}",          # in case of linux or mac change "-n" to "-c"
        shell=True,
        capture_output=True,
        text=True
    )
    return result.returncode == 0


# Main logic to run all 

print("=== Simple Network & File Utility Tool ===")

file_path = r"D:\Network-File-Utility\file.txt"

print(check_file(file_path))

# only run further if file exists and not empty
if os.path.exists(file_path) and os.path.getsize(file_path) > 0:
    lines, words = count_lines_words(file_path)
    print("Lines:", lines)
    print("Words:", words)

    # optional: ask user if they want to clean wordlist
    choice = input("Do you want to clean this file? (yes/no): ").lower()
    if choice == "yes":
        output_file = "cleaned_output.txt"
        clean_wordlist(file_path, output_file)
        print(f"Cleaned file saved as {output_file}")

ip = input("Enter IP to ping: ")

if ping_host(ip):
    print("Host is reachable")
else:
    print("Host is unreachable")