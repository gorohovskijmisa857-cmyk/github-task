def read_data(input_file, output_file):
    try:
        with open(input_file) as file:
            with open(output_file, mode='w') as out_file:
                file.readline()
                for row in file.readlines():
                    print(row .split(',')[1])
                    out_file.write(row.split(',')[1])
                    out_file.write('\n')
    except FileNotFoundError:
        print(f"File {input_file} not found")
    except:
        print('something went wrong')

# read_data('example.csv', 'output.txt')
# read_data('example.csv', 'output1.txt')
# read_data('example123.csv', 'output2.txt')
read_data('output.txt', 'output2.txt')