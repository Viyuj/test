
fileFrom = open("C:\\Users\\3231e\\OneDrive\\Рабочий стол\\hppa.txt", "r")
fileTo = open("path", "w")

line = fileFrom.readline()
fileTo.write(fileFrom.read())
countLines = 1
while line != "":
    fileTo.write(str(countLines) + " - " + line)
    line = fileFrom.readline()
    countLines += 1

fileFrom.close()
fileTo.close()