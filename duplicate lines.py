inputfile = open("myfile.txt", "w")
inputfile.write(
    "hello i am student\n"
    "hello i am learning coding\n"
    "hello i am student\n"
    "hello i am learning python\n"
)
inputfile.close()

inputfile = open("myfile.txt", "r")
outputfile = open("outputfile.txt", "w")
lines_seen_so_far = set()
print("Eliminating the duplicate lines")
for line in inputfile:
    if line not in lines_seen_so_far:
        outputfile.write(line)
        lines_seen_so_far.add(line)
inputfile.close()
outputfile.close()
print("Duplicate lines removed successfully!")