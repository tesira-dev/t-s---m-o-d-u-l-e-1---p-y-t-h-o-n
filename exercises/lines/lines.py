import sys
if len(sys.argv) !=2:
    sys.exit("Usage:python lines.py <filename>")

filename = sys.argv[1]

try:
    with open(filename, "r") as file:
        count = 0
        for line in file:
            if line.strip() == "" or line.strip().startswith("#"):
                continue
            count = count + 1
        print(count)

except FileNotFoundError:
    print("File not found")
        
        