
def read_file(filename):
    #reads gnomad constraint file into a list of dicts

    output_list = []
    with open (filename) as f:
        for entry in f:
            output_list.append(parse_line(entry))
    return output_list

def parse_line(line):
    #parse a file line into a dict

    keys = ['gene', 'transcript', 'mis_z', 'loeuf']  # these are the four columns of the datafile
    values = line.strip().split(",")
    return dict(zip(keys, values))  # zip keys and values into a dict


def find_gene(search, gnomad_list):
    #find a value in gnomad_list using the gene id in search

    for entry in gnomad_list:
        if entry['gene'] == search:
            return entry
    return None


if __name__ == '__main__':
    gnomad = read_file('gnomad_constraint.csv')
    print(find_gene("ZPBP", gnomad))
    