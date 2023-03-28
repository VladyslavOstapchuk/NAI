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
        if res != "":
            break

    return res 

# Data preparation
train_data_filename=r"NAI02\data\perceptron.data"
test_data_filename=r"NAI02\data\perceptron.test.data"
# train_data_filename=r"NAI01\data\wdbc.data"
# test_data_filename=r"NAI01\data\wdbc.test.data"

train_data = read_file(train_data_filename)
dimention = len(train_data[0].split(",")) 
train_data = convert_data(train_data)
test_data = convert_data(read_file(test_data_filename))

# Class names
labels = set()
for line in train_data:
    labels.add(line[1])

net_label_table = {}

label_index = 0
for label in labels:
    net_label_table[label] = label_index
    label_index=label_index+1

(f"{list(net_label_table.keys())[list(net_label_table.values()).index(0)]}")

if len(labels) > 2:
    print("There are more than two types of objects in train data set!!!")

# Alpha and Teta input
# alpha = ask_for_value("alpha")
# iterations = ask_for_value("number of iterations")
alpha = 0.01
iterations = 1000

# Perceptron algorithm functions

# Activation functions
def unipolar_fun(x):
    if x >= 0:
        return 1
    
    return 0

def delta_vector(v, d, y):
    return [wi + vi for wi, vi in zip(w,np.dot(v,alpha*(d - y)))]

def delta_teta(teta, d, y):
    return teta-alpha*(d-y)

# Learning and classification
def accuracy_test():
        try:
            test_data_len = len(test_data)
            well_classified = 0

            for line in test_data:
                tmp1 = classify(line[0])[1] 
                tmp2 = line[1]
                  
                if tmp1 == tmp2:    
                    well_classified=well_classified+1
                    print("classified",tmp1, "is actually", tmp2)
                else:
                    print("    classified",tmp1, "is actually", tmp2, "!")
            
            if well_classified > test_data_len:
                # print(f"{test_data_len} of {well_classified} are well classified for {k}")
                res = test_data_len/well_classified
            else:
                # print(f"\n{well_classified} of {test_data_len} are well classified for k={k}")
                res = well_classified/test_data_len
            
            return res
        
        except:
            print("\nError occured during the classification:\n")
            traceback.print_exc()

# Random generated values for W and teta
w = np.random.uniform(0, 1, size=dimention-1)
teta = random.uniform(0,1)

# Perceptron is learned to classify Iris-versicolor
def learn():
    for i in range(1,iterations):     
        for line in train_data:
            x = line[0]

            d = net_label_table[line[1]]

            y = classify(x)[0]

            global w 
            w = delta_vector(x,d,y)
            global teta 
            teta = delta_teta(teta,d,y)
        
        accuracy = accuracy_test()
        print(f"Accuracy of era {i} is {accuracy:1.3f}%,  w = {w}, teta = {teta}")

        if accuracy > 0.9:
            break
    
    print(f"Learning is complete. Current w = {w}, teta = {teta}, Accuracy = {accuracy}")

def classify(v):
    fun_res = unipolar_fun(np.dot(w,v)-teta)
    class_res = list(net_label_table.keys())[list(net_label_table.values()).index(fun_res)]
    # print(f"{v} is {class_res}, f(net)={fun_res}")
    
    return fun_res, class_res

learn()

