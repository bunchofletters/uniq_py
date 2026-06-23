Bare bone Linux Uniq built in python

- supports writing to STDOUT or Reading from STDIN

- Support one command argument per run

- supported cmd argument include

|Command| Function|
|:--------:|:----------:|
|"-c" or "-count"    | adds the number of time the line appears to the left of the line |
|"-d" or "-repeated" | write out only the lines that appears more than once|
|"-u" | write out only the lines that appears once

- designed for cli, so the file has to be ran with "python uniq.py [argument?] [input?] [output?]". Also accepts input from piping