import string
import numpy as np
import random
import matplotlib.pyplot as plt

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

    #Vector normalization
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

def ui():
    # Alpha and max iterations input
    while(True):
        while(True):
            alpha = ask_for_value("alpha")
            try:
                alpha = float(alpha)
                break
            except:
                print("Alpha must be numerical value greater than 0")
            
        while(True):
            iterations = ask_for_value("max number of iterations")
            try:
                iterations = int(iterations)
                break
            except:
                print("Number of iterations must be integer numerical value greater than 0")

        if (float(alpha) > 0 and iterations > 0):
            break
        else:
            print("Alpha and max number of iterations must be positive value")
        
    # Manual text classification input
    while(True):
        x = ask_for_value("Enter data separeted by coma or 'q' to quit")
        
        if x == "q":
            break
        else:
            try:
                x = convert_to_vector(x)
                
                if len(x) != dimention-1:
                    raise Exception("Incorrect data format. Test data attributes and classified data attributes numbers are different. Please, try again...")

                res = classify(x)
                print(f"{x} is classified as {res[1]}, f(net) = {res[0]}")    

            except Exception as e:
                print(e)

train_data = convert_data(read_file(train_data_filename))
test_data = convert_data(read_file(test_data_filename))
dimention = len(train_data[0][1])

# TODO Move to UI
iterations = 70
accuracy_bound = 0.99
alpha = 0.7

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
        for i in range(1,iterations):     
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

        print(f"\nLearning is complete for alpha = {self.alpha}, iterations = {iterations}. Current w = {self.w}, teta ~ {self.teta:1.2f}, Accuracy ~ {accuracy:1.3f}%\n")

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
    return max(perceptrons.items(), key=lambda x: x[1].classify(convert_to_vector(text)))[0]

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
                    print("classified",tmp1, "is actually", tmp2)
                else:
                    print("    classified",tmp1, "is actually", tmp2, "!")
                
            if well_classified > test_data_len:
                print(f"{test_data_len} of {well_classified} are well classified")
                res = test_data_len/well_classified
            else:
                print(f"\n{well_classified} of {test_data_len} are well classified")
                res = well_classified/test_data_len
                
                return res
            
        except Exception as e:
            print("\nError occured during the classification:\n",e)
            
print(f"current accuracy is {accuracy_test()}")

classify("Borowiec Stary – dawna gromada, czyli najmniejsza jednostka podziału terytorialnego Polskiej Rzeczypospolitej Ludowej w latach 1954–1972. Gromady, z gromadzkimi radami narodowymi (GRN) jako organami władzy najniższego stopnia na wsi, funkcjonowały od reformy reorganizującej administrację wiejską przeprowadzonej jesienią 1954 do momentu ich zniesienia z dniem 1 stycznia 1973, tym samym wypierając organizację gminną w latach 1954–1972. Gromadę Borowiec Stary z siedzibą GRN w Borowcu Starym (w obecnym brzmieniu Stary Borowiec) utworzono – jako jedną z 8759 gromad na obszarze Polski – w powiecie konińskim w woj. poznańskim, na mocy uchwały nr 25/54 WRN w Poznaniu z dnia 5 października 1954. W skład jednostki weszły obszary dotychczasowych gromad Borowiec Nowy, Borowiec Stary, Ciświca Stara, Konary i Zaguźnica oraz miejscowość Huta Stara z dotychczasowej gromady Junno ze zniesionej gminy Grodziec w tymże powiecie. Dla gromady ustalono 13 członków gromadzkiej rady narodowej. Gromadę zniesiono 1 stycznia 1959, a jej obszar włączono do gromady Grodziec w tymże powiecie")
