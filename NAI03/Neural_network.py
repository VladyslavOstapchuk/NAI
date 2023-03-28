import string
import numpy as np
import random
import traceback

# Data preparation
train_data_filename=r"NAI03\data\lang.train.csv"
test_data_filename=r"NAI03\data\lang.test.csv"

# Read data from file
def read_file(file_name):
    with open(file_name, encoding="utf8") as file:
        lines = file.readlines()

    return lines

def normalize_vector(v):
    return v / np.linalg.norm(np.array(v))

def convert_to_vector(line):
    res = []
    
    line = line.lower()
    for letter in string.ascii_lowercase:
        res.append(line.count(letter)) 

    return normalize_vector(res)

def convert_data(data):
    res = []
    for line in data:
        line = line.split(",",1)
        res.append([line[0], convert_to_vector(line[1])])

    return res

# UI
def ask_for_value(variable):
    while True:
        res = input(f"Please enter {variable}: ")
        if res != "":
            break

    return res 

train_data = convert_data(read_file(train_data_filename))
test_data = convert_data(read_file(train_data_filename))
dimention = len(train_data[0][1])

iterations = 1000
accuracy_bound = 0.9
alpha = 0.1

class Perceptron:
    def __init__(self, train_data,accuracy_bound, class_name, iterations, dimention, alpha):
        # Random generated values for W and teta
        self.w = np.random.uniform(0, 1, size=dimention)
        self.teta = random.uniform(0,1)
        self.iterations = iterations
        self.train_data = train_data
        self.accuracy_bound = accuracy_bound
        self.alpha = alpha
        self.class_name = class_name

        # self.learn(iterations)

    # Activation functions
    def binary_fun(x):
        if x >= 0:
            return 1
        
        return 0
    
    def linear_fun(x):
        return x

    # Delta functnions 
    
    def delta_vector(self,v, d, y):
        return [wi + vi for wi, vi in zip(self.w,np.dot(v,self.alpha*(d - y)))]
  
    def delta_teta(teta, d, y):
        return teta-alpha*(d-y)

    # Classification function
    
    def classify(self,v):
        fun_res = Perceptron.binary_fun(np.dot(self.w,v)-self.teta)
        # print(f"{v} is {class_res}, f(net)={fun_res}")
        
        return fun_res

    # Perceptron learn function
    def learn(self, iterations):
        for i in range(1,iterations):     
            for line in train_data:
                x = line[1]

                # TODO Can cause some problems
                d = 1
                y = Perceptron.classify(self,x)

                self.w = Perceptron.delta_vector(self,x,d,y)
                self.teta = Perceptron.delta_teta(self.teta,d,y)
            
            accuracy = Perceptron.accuracy_test(self)
            # print(f"Accuracy of era {i} ~ {accuracy:1.3f}%,  w = {self.w}, teta ~ {self.teta:1.2f}")

            if accuracy > self.accuracy_bound:
                break
    
        print(f"\nLearning is complete for alpha = {self.alpha}, iterations = {iterations}. Current w = {self.w}, teta ~ {self.teta:1.2f}, Accuracy ~ {accuracy:1.3f}%\n")

    # Learning and classification
    def accuracy_test(self):
            try:
                test_data_len = len(test_data)
                well_classified = 0

                for line in test_data:
                    tmp1 = Perceptron.classify(self,line[1])
                    tmp2 = line[1]
                    
                    if tmp1 == 1 and tmp2 == self.class_name:    
                        well_classified=well_classified+1
                    #     print("classified",tmp1, "is actually", tmp2)
                    # else:
                    #     print("    classified",tmp1, "is actually", tmp2, "!")
                
                if well_classified > test_data_len:
                    # print(f"{test_data_len} of {well_classified} are well classified for {k}")
                    res = test_data_len/well_classified
                else:
                    # print(f"\n{well_classified} of {test_data_len} are well classified for k={k}")
                    res = well_classified/test_data_len
                
                return float(res)
            
            except:
                print("\nError occured during the classification:\n")
                traceback.print_exc()
    
    # To string
    def __str__(self):
        return f"w = {self.w} teta = {self.teta} "

# Class names
labels = set()

for line in train_data:
    labels.add(line[0])

data_sets = []

for l in labels:
    data_sets.append(list(filter(lambda x: x[0] == l,train_data)))

net_label_table = {}

# Creating and learning perceptrons
for label,data_set in zip(labels,data_sets):
    net_label_table[label] = Perceptron(data_set, accuracy_bound, label, iterations, dimention, alpha)

def classify(text):
    for label, perceptron in net_label_table.items():
        print(f"{label} f(net)= {perceptron.classify(convert_to_vector(text))}")

for label, perceptron in net_label_table.items():
    perceptron.accuracy_test()

# classify(text="Test text")

# Alpha and max iterations input
# while(True):
#     while(True):
#         alpha = ask_for_value("alpha")
#         try:
#             alpha = float(alpha)
#             break
#         except:
#             print("Alpha must be numerical value greater than 0")
        
#     while(True):
#         iterations = ask_for_value("max number of iterations")
#         try:
#             iterations = int(iterations)
#             break
#         except:
#             print("Number of iterations must be integer numerical value greater than 0")

#     if (float(alpha) > 0 and iterations > 0):
#         break
#     else:
#         print("Alpha and max number of iterations must be positive value")
    
# # Manual text classification input
# while(True):
#     x = ask_for_value("Enter data separeted by coma or 'q' to quit")
    
#     if x == "q":
#         break
#     else:
#         try:
#             x = convert_to_vector(x)
            
#             if len(x) != dimention-1:
#                 raise Exception("Incorrect data format. Test data attributes and classified data attributes numbers are different. Please, try again...")

#             res = classify(x)
#             print(f"{x} is classified as {res[1]}, f(net) = {res[0]}")    

#         except Exception as e:
#             print(e)