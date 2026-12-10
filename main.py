with open('example.csv') as file:
    l=list() #l = []
    file.readline()
    for row in file.readlines():
        print(row .split(',')[1])
        l.append(row .split(',')[1])

    print(l)