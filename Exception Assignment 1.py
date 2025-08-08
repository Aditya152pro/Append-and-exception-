d = input('Enter the name of the project to be read')
try:
    f1 = open(d,'r+')
    n = 0
    for l in f1:
        n +=1
        print('Line ', n ,l.rstrip("\n"))
except FileNotFoundError:
    print('The File ',d,' not found')