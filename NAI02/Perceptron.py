import numpy as np
import random
import traceback
import matplotlib.pyplot as plt

# Read all lines from file
def read_file(file_name):
    with open(file_name) as file:
        lines = file.readlines()

    return lines

# Convert data line to vector
def convert_to_vector(line):
    line = line.split(",")

    if len(line) == dimention:
        # From file
        return [[float(val) for val in line[:dimention-1]],line[dimention-1].rstrip("\n")]

    # Entered manualy  
    return [float(val) for val in line[:dimention-1]]

# Convert whole file to vectors
def convert_data(data):
    res = []
    for line in data:
        res.append(convert_to_vector(line))

    return res

def check_data(data):
    columns = len(data[0])
    for line in data:
        if len(line) != columns:
            return False

    return True

# UI
def ask_for_value(variable):
    while True:
        res = input(f"Please enter {variable}: ")
        if res is not "":
            break

    return res 

# Data preparation
train_data_filename=r"NAI02\data\perceptron.data"
test_data_filename=r"NAI02\data\perceptron.test.data"

train_data = read_file(train_data_filename)
dimention = len(train_data[0].split(",")) 
train_data = convert_data(train_data)
test_data = convert_data(read_file(test_data_filename))

# Class names
labels = set()
for line in train_data:
    labels.add(line[1])

net_label_table = {}

for i, label in labels:
    net_label_table[label] = i

if len(labels) > 2:
    print("There are more than two types of objects in train data set")

# TODO Create input
# Perceptron algorithm functions

# Functions required for learning
def unipolar_fun(x):
    if x >= 0:
        return 1
    
    return 0

alpha = ask_for_value("alpha")

def delta_vector(v, d, y):
    return [wi + vi for wi, vi in zip(w,np.dot(v,alpha*(d-y)))]

def delta_teta(teta, d, y):
    return teta-alpha*(d-y)

# Learning and classification
def accuracy_test():
        try:
            test_data_len = len(test_data)
            well_classified = 0

            for line in test_data:
                tmp1 = line[1]
                tmp2 = classify(line[0])
                  
                if tmp1 == tmp2:    
                    well_classified=well_classified+1
                #     print("classified",tmp1, "is actually", tmp2)
                # else:
                #     print("    classified",tmp1, "is actually", tmp2 + "!")
            
            if well_classified > test_data_len:
                # print(f"{test_data_len} of {well_classified} are well classified for {k}")
                res = test_data_len/well_classified*100
            else:
                # print(f"\n{well_classified} of {test_data_len} are well classified for k={k}")
                res = well_classified/test_data_len
            
            return res
        
        except:
            print("\nError occured during the classification:\n")
            traceback.print_exc()

iterations = ask_for_value("number of iterations")

# Random generated values for W and teta
w = np.random.uniform(0, 1, size=dimention)
teta = random.uniform(0,1)

# Perceptron is learned to classify Iris-versicolor
def learn(iterations,w,teta):
    for i in range(1,iterations):     
        for line in train_data:
            x = line[0]    
            d = net_label_table[line[1]]
            y = classify(x)

            w = delta_vector(x,d,y)
            teta = delta_teta(teta,d,y)
        
        accuracy = accuracy_test()
        if accuracy > 0.9:
            break
        else:
            print(f"Accuracy of era {i} is {accuracy}")
    
def classify(v):
    res = unipolar_fun(np.dot(w,v)-teta)
    return res

def test_iteration():
    w = [2,-1,4,1]
    x = [7,-2,-5,4]
    teta = 3

    d = 1
    alpha = 0.5

    y = classify(x)

    w = delta_vector(x,d,y)
    teta = delta_teta(teta,d,y)

    print(f"w = {w}, teta = {teta}, test = {np.dot(w,2)}")