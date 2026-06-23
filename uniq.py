import hashlib
import sys

inpt = ""
# if __name__ == "__main__":
#     inpt = input("File to Uniq: ").split(" ")
# else:
inpt = sys.argv[1:]


if len(inpt) == 0 or len(inpt) > 2:
    exit("Too Little or Too Many Input")

_in = 0
_out = 1
specialMod = -1

def parseInput(argument):
    global _in, _out, specialMod
    #argument has at least 1 argument
    if "-" in argument[0]:
        if len(argument[0]) > 1:
            if argument[0] == "-c" or argument[0] == "--count":
                specialMod = 0
            elif argument[0] == "-d" or argument[0] == "--repeated":
                specialMod = 1
            elif argument[0] == "-u":
                specialMod = 2
        else:
            _in = 0
        if len(argument) == 2:
            _in = argument[1]
        elif len(argument) == 3:
            _out = argument[2]
            _in = argument[1]
    elif "-" not in argument[0]:
        if len(argument) == 1:
            _in = argument[0]
        elif len(argument) == 2:
            _in = argument[0]
            _out = argument[1]    

parseInput(inpt)
shaDict = {}

def stdUniq(f): 
    with open(_out, 'w') as f2:
        for line in f.readlines():
            hash = hashlib.sha256(line.encode()).hexdigest()
            if hash not in shaDict:
                shaDict[hash] = 1            
                f2.write(line)

def countUniq(f):
    for line in f.readlines():
        hash = hashlib.sha256(line.encode()).hexdigest()
        if hash not in shaDict:
            shaDict[hash] = [line, 1]
        elif hash in shaDict:
            shaDict[hash][1] += 1
    key = shaDict.keys()    
    with open(_out, 'w') as f2:
        for k in key:
            f2.write(str(shaDict[k][1]) + " " + shaDict[k][0])

def repeatUniq(f):
    for line in f.readlines():
        hash = hashlib.sha256(line.encode()).hexdigest()
        if hash not in shaDict:
            shaDict[hash] = [line, 1]
        elif hash in shaDict:
            shaDict[hash][1] += 1
    key = shaDict.keys()    
    with open(_out, 'w') as f2:
        for k in key:
            if shaDict[k][1] > 1:
                f2.write(shaDict[k][0])
def UniqUniq(f):
    for line in f.readlines():
        hash = hashlib.sha256(line.encode()).hexdigest()
        if hash not in shaDict:
            shaDict[hash] = [line, 1]
        elif hash in shaDict:
            shaDict[hash][1] += 1
    key = shaDict.keys()    
    with open(_out, 'w') as f2:
        for k in key:
            if shaDict[k][1] == 1:
                f2.write(shaDict[k][0])
    
with open(_in, 'r') as f:
    if specialMod == -1:
        stdUniq(f)
    elif specialMod == 0:
        countUniq(f)
    elif specialMod == 1:
        repeatUniq(f)
    elif specialMod == 2:
        UniqUniq(f)