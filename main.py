def read_data(input_file, output_file):
    #function to read the data and write it to the output file
    try:
        with open(input_file) as file: # read input file
            with open(output_file, mode='w') as out_file: # open to write to the output file
                file.readline() # skip title line
                for row in file.readlines(): # read rows from the input_file
                    print(row .split(',')[1]) # extract value from the row and print it
                    out_file.write(row.split(',')[1]) # extract value from the row and write it to the out_file
                    out_file.write('\n') # write new line sign to the out_file
    except FileNotFoundError: # catch  FileNotFoundError
        print(f"File {input_file} not found")
    except: # catch all other errors
        print('something went wrong')

# read_data('example.csv', 'output.txt')
# read_data('example.csv', 'output1.txt')
# read_data('example123.csv', 'output2.txt')
read_data('output.txt', 'output2.txt')