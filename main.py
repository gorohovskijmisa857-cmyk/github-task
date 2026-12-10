with open('example.csv') as file:
    with open('output.txt', mode='w') as out_file:

        file.readline()
        for row in file.readlines():
            print(row .split(',')[1])
            out_file.write(row.split(',')[1])
            out_file.write('\n')