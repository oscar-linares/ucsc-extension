def process(infile, outfile):
    with open(infile) as fin, open(outfile, 'w') as fout:
        pass

def verify(index, outfile, testfile):
    out_data = [line.strip() for line in open(outfile)]
    test_data = [line.strip() for line in open(testfile)]
    print(f'{index}. {'success' if out_data == test_data else 'failure'}')


for i in range(1, 11):
    infile = f'filename/{i}.in'
    outfile = f'filename/{i}.out'
    testfile = f'filename/{i}.out.test'
    process(infile, testfile)
    verify(i, outfile, testfile)