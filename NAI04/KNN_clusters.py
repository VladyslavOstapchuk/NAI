import random, math, traceback, numpy as np, copy

# read all lines from file
def read_file(file_name):
    with open(file_name) as file:
        lines = file.readlines()

    return lines

# convert data line to vector
def convert_to_vector(line):
    line = line.split(",")

    if len(line) == dimention:
        # From file
        return [np.array([float(val) for val in line[:dimention-1]]),line[dimention-1].rstrip("\n")]

    raise Exception("Wrong line format")

# convert whole file to vectors
def convert_data(data):
    res = []
    for line in data:
        res.append(convert_to_vector(line))

    return res

# Eulkides distance
def get_distance(v1,v2):
    try:
        if len(v1) == len(v2):
            line_len = len(v1)
            return math.sqrt(sum([(v1[i]- v2[i])**2 for i in range(line_len)]))
    except:
        print("Error during distance calculation:")
        print(traceback.format_exc().splitlines()[-1])

# data preparation
data_filename=r"NAI04\data\iris.data"
data = read_file(data_filename)
dimention = len(data[0].split(","))
data = convert_data(data) 

# UI
def ask_for_value(variable):
    while True:
        res = input(f"Please enter {variable}: ")
        if res != "":
            break
            
    return res

# k input
while(True):
    k = ask_for_value("k (amount of clusters)")
    try:
        k = int(k)
        if k < 1 or k > len(data):
            raise Exception
        break
    except:
        print(f"Wrong k format. K must be an integer value in bound (1,{len(data)})")

class Cluster:
    def __init__(self, centroid, title):
        self.elements = []
        self.centroid = centroid
        self.title = title
        
    # get new centroid for clusters
    def get_new_centroid(self):
        # find average vector for all clusters elements
        self.centroid = np.mean(self.elements, axis=0)
    
    def reset_elements(self):
        self.elements = []
    
    # add element to the clusters
    def add(self,element):
        self.elements.append(element)

    def get_total_distance(self):
        total_distance = 0
       
        for e in self.elements:
            total_distance = total_distance + get_distance(self.centroid, e)
            
        return total_distance

    def __str__(self):
        tmp = []
        for e in self.elements:
            tmp.append(list(e))
            
        return f"{self.title}: centroid = {list(self.centroid)}, elements = {len(tmp)}"

def get_total_distance():
    total_distance = 0
    for c in clusters:
        total_distance = total_distance + c.get_total_distance()
        
    return total_distance

# create clusters with centroid randomly picked from data set
potential_centroids = [sublist[0] for sublist in data]
clusters = []

# create k centroids
for i in range(1,k+1):
    # randomly pick one of observations as centroid 
    clusters.append(Cluster(potential_centroids.pop(random.randrange(len(potential_centroids))), f"Group {i}"))

# add centroid to elements
for c in clusters:
    c.add(c.centroid)

def group():
    for line in data:
        # get the closest centroid
        group = sorted(clusters, key=lambda c: get_distance(c.centroid, line[0]))[0]
        # print(f"{line} was added to group '{group}'")
        # add to group with closest centroid
        group.add(line[0])
        
    # count new centroid
    for c in clusters:        
        c.get_new_centroid()
    
    for c in clusters:
        print(f"{str(c)}")
        
    print(f"TOTAL DISTANCE: {get_total_distance()}\n")

# check if clusters were changed
old_clusters = None
# def any_changes():
#     for c in clusters:
#         for e in c.elements:
#             e = e.tolist()

#     for c in old_clusters:
#         for e in c.elements:
#             e = e.tolist()
    
#     # for i in range(len(clusters)):
#     #     if clusters[i].elements != old_clusters[i].elements:
#     #         print(f"Old and current clusters are different\n")
#     #         return True

#     for i in range(len(clusters)):
#         if len(clusters[i].elements) != len(old_clusters[i].elements):
#             return True
            
#         for j in range(len(clusters[i].elements)):
#             if clusters[i].elements[j] != old_clusters[i].elements[j]:
#                 return True

#     print(f"Old and current clusters are the same. End of the algorithm\n")
#     return False


def any_changes():
    for i in range(len(clusters)):
        if len(clusters[i].elements) != len(old_clusters[i].elements):
            return True
            
        for j in range(len(clusters[i].elements)):
            if len(clusters[i].elements[j]) != len(old_clusters[i].elements[j]):
                return True
            
            for t in range(len(clusters[i].elements[j])):
                if clusters[i].elements[j][t] != old_clusters[i].elements[j][t]:
                    return True

    print(f"Old and current clusters are the same. End of the algorithm\n")
    return False

# test example
def test():
    clusters = []
    clusters.append(Cluster([2,4],"C1"))
    clusters.append(Cluster([5,4],"C2"))

    data_filename=r"NAI04\data\test.data"
    data = read_file(data_filename)
    data = convert_data(data) 

# start of algorithm
old_clusters = copy.deepcopy(clusters)
while (True):    
    group()

    # check if clusters are changed after group operation
    if not any_changes():
        break

    # save current iteration for future compare
    old_clusters = copy.deepcopy(clusters)
    
    # reset current iteration clusters
    for c in clusters:
        c.reset_elements()