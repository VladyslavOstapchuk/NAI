import string
import numpy as np
import random
from termcolor import colored

# Data preparation
train_data_filename=r"NAI03\data\lang.train.csv"
test_data_filename=r"NAI03\data\lang.test.csv"

# train_data_filename=r"NAI03\data\my_test_data\lang.train.csv"
# test_data_filename=r"NAI03\data\my_test_data\lang.test.csv"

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

    #Vector normalization
    return normalize_vector(res)

def convert_data(data):
    res = []
    l = 1
    for line in data:
        l+=1
        try:
            line = line.split(",",1)

            if(line[0] == "" or line[1] == ""):
                raise Exception()

            res.append([line[0], convert_to_vector(line[1])])
        except:
            print(f"Line {l}. has wrong format. Use proper format: language,text ")
    return res

def ask_for_value(variable):
    while True:
        res = input(f"Please enter {variable}: ")
        if res != "":
            break

    return res 

train_data = convert_data(read_file(train_data_filename))
test_data = convert_data(read_file(test_data_filename))

dimention = len(train_data[0][1])

while(True):
            iterations = ask_for_value("number of iterations")
            try:
                iterations = int(iterations)
                break
            except:
                print("Number of iterations must be integer numerical value greater than 0")

while(True):
            alpha = ask_for_value("alpha")
            try:
                alpha = float(alpha)
                break
            except:
                print("Alpha must be numerical value greater than 0")

while(True):
            accuracy_bound = ask_for_value("accuracy bound(%)")
            try:
                accuracy_bound = float(accuracy_bound)
                if accuracy_bound > 100 or accuracy_bound <= 0:
                    raise Exception
                accuracy_bound /= 100

                break
            except:
                print("Accuracy_bound must be numerical value greater than 0 but less than 100")

print()

# Perceprton
class Perceptron:
    def __init__(self, train_data,accuracy_bound, class_name, iterations, dimention, alpha):
        # Random generated values for W and teta
        self.w = np.random.uniform(0, 1, size=dimention)
        self.teta = random.uniform(0,1)
        
        # Data from user
        self.iterations = iterations
        self.train_data = train_data
        self.accuracy_bound = accuracy_bound
        self.alpha = alpha
        self.class_name = class_name

        # Learning
        self.learn(iterations)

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
        # if fun_res > 0:
        #     print(f"is {self.class_name}")
        # else:
        #     print(f"is not {self.class_name}")
        return fun_res

    # Perceptron learn function
    def learn(self, iterations):        
        for i in range(iterations):     
            for line in train_data:
                # Classified vector
                x = line[1]
                # net
                y = Perceptron.classify(self,x)
                
                # Expected net value
                if line[0] == self.class_name:
                    d = 1
                else:
                    d = 0

                # Learning
                self.w = Perceptron.delta_vector(self,x,d,y)
                self.teta = Perceptron.delta_teta(self.teta,d,y)
            
            # Accuracy check
            accuracy = Perceptron.accuracy_test(self)
            # print(f"\nAccuracy of era {i} ~ {accuracy:1.3f}%,  w = {self.w}, teta ~ {self.teta:1.2f}")
            if accuracy > self.accuracy_bound:
                break

        # print(f"\nLearning is complete for alpha = {self.alpha}, iterations = {iterations}. Current w = {self.w}, teta ~ {self.teta:1.2f}, Accuracy ~ {accuracy:1.3f}%\n")
        print(f"Learning of {self.class_name} perceprton is complete for alpha = {self.alpha}, iterations (era) = {i+1}/{iterations}, Accuracy ~", colored(f"{accuracy:1.3f}","green") + "%")

    # Learning and classification
    def accuracy_test(self):
        try:
            test_data_len = len(test_data)
            well_classified = 0

            for line in test_data:
                tmp1 = Perceptron.classify(self,line[1])
                tmp2 = line[0]
                
                if (tmp1 == 1 and tmp2 == self.class_name) or (tmp1 != 1 and tmp2 != self.class_name):    
                    well_classified=well_classified+1
                    # print("classified as",tmp2, "is actually", self.class_name)
                    # else:
                    #     print("    classified as",tmp2, "is actually", self.class_name, "!")
            
            if well_classified > test_data_len:
                res = test_data_len/well_classified
            else:
                res = well_classified/test_data_len
            return res 
        except Exception as e:
            print("\nError occured during the classification:\n")
            print(e)
                
    # To string
    def __str__(self):
        return f"name = {self.class_name}, alpha = {self.alpha}, w = {self.w}, teta = {self.teta}, accuracy bound = {self.accuracy_bound} "

# Class names
labels = set()
for line in train_data:
    labels.add(line[0])

# Creating and learning perceptrons
perceptrons = {}
for label in labels:
    perceptrons[label] = Perceptron(train_data, accuracy_bound, label, iterations, dimention, alpha)

def classify(text):
    res =  max(perceptrons.items(), key=lambda x: x[1].classify(convert_to_vector(text)))[0]
    if res == None:
        return colored("It's hard to classify which language it is.","red")
    
    return res

def accuracy_test():
    with open(test_data_filename, encoding="utf8") as file:
        lines = file.readlines()
        try:
            test_data_len = len(lines)
            well_classified = 0

            for line in lines:
                line = line.split(",",1)
                  
                tmp1 = classify(line[1])
                tmp2 = line[0]
                    
                if tmp1 == tmp2:    
                    well_classified=well_classified+1
                #     print("classified",tmp1, "is actually", tmp2)
                # else:
                #     print("    classified",tmp1, "is actually", tmp2, "!")
                
            if well_classified > test_data_len:
                print(colored(f"{test_data_len} of {well_classified}", "green") ,"values from data set are well classified")
                res = test_data_len/well_classified
            else:
                print(colored(f"\n{well_classified} of {test_data_len}","green") ,"values from data set are well classified")
                res = well_classified/test_data_len
                
                return res
            
        except Exception as e:
            print("\nError occured during the classification:\n",e)
            
print(f"\nCurrent accuracy is", colored(f"{accuracy_test()*100:1.2f}%","green"), "and able to classify languages listed below:\n")

for perceptron in perceptrons:
    print("*",perceptron)

print()

# Manual input of values to classify
while(True):
    x = ask_for_value("data separeted by coma or 'q' to quit")
    
    if x == "q":
        break

    else:
        try:
            if x.isnumeric() or x=="":
                raise Exception("Wrong data format. Text value can't by empty or consist of only numeric characters")

            res = classify(x)
            print("\nEntered text is classified as", colored(res,"green"),"\n")    

        except Exception as e:
            print(e)