def read_file(filename):
    ID_frequencies = {}
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f.readlines():
            s = line.strip()
            if s.isdigit():
                ID = int(s)
                if ID in ID_frequencies.keys():
                    ID_frequencies[ID] += 1
                else:
                    ID_frequencies[ID] = 1
    sorted_IDs = sorted(ID_frequencies.items(), key=lambda x: x[1], reverse=True)

    return sorted_IDs


sorted_IDs = read_file("input.txt")

def solve_p1(IDs):
    (x, _), (y, _), (z, _) = IDs[:3]
    return x * y * z 

print(solve_p1(sorted_IDs))

def solve_p2(IDs):
    (x, _), (y, _), (z, _) = IDs[-3:]
    return x * y * z 


print(solve_p2(sorted_IDs))
