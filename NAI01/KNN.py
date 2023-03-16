import math
import traceback
import matplotlib.pyplot as plt

# Read all lines from file
def read_file(file_name):
    with open(file_name) as file:
        lines = file.readlines()

    return lines

train_data_filename=r"data\iris.data"
test_data_filename=r"data\iris.test.data"

train_data_filename=r"data\wdbc.data"
test_data_filename=r"data\wdbc.test.data"

# train_data = read_file(r"iris.data")
train_data = read_file(train_data_filename)
# Get amount of columns in train data set
dimention = len(train_data[0].split(",")) 

# Convert data line to vector
def convert_to_vector(line):
    line = line.split(",")
    #there is the problem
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

train_data = convert_data(train_data)

# Check if all records in data set have the same columns number
def check_data(data):
    columns = len(data[0])
    for line in data:
        if len(line) != columns:
            return False

    return True

# Get distacnce between two points represented by vector
def get_distance(v1,v2):
    try:
        if len(v1) == len(v2):
            line_len = len(v1)
            return math.sqrt(sum([(v1[i]- v2[i])**2 for i in range(line_len)]))
    except:
        print("Error during distance calculation:")
        print(traceback.format_exc().splitlines()[-1])

print_flag = True

# Classification
if (check_data(train_data)):
    # Get labels from the train data set
    labels = set()
    for line in train_data:
        labels.add(line[1])

    def classify(k, value_to_classify):
        #Top k simular observations
        top_k_simular = sorted(train_data, key=lambda e: get_distance(e[0], value_to_classify))[:k]

        # List of probable types based on top k observations
        tmp = []
        for line in top_k_simular:
            tmp.append(line[1])

        # Count types appeared the most among possible types
        result = {}
        for label in labels:
            result[label] = tmp.count(label)
            # print(f"probability that observation {value_to_classify} is {label} is {(tmp.count(label)/k)*100}%")

        result = max(result.items(), key=lambda e: e[1])
        
        if print_flag:
            print(f"observation {value_to_classify} is {(result[1]/k)*100}% {result[0]} for k={k}")

        return result[0]

    # Interactive mode
    value = ""
    while(True):
        print("Enter k value, positive integer value representing count of nearest neighbours and observation represented by dimentions separated by comma. For example 3 for k and 5.7,2.9,4.2,1.3 for observation.")
        
        # Input
        try:
            k = int(input("Enter k: ").strip())
            value = convert_to_vector(input("Enter data (values separated by comma):").strip())
        except:    
            print("\nData format is not correct. Enter k, positive integer number of nearest neighbours and observation represented by float values separated by comma and try again. For example 5.7,2.9,4.2,1.3.")
        
        # Classification
        try:
            classify(k,value)
        except:
            print("\nError occured during the classification:")
            print(traceback.format_exc().splitlines()[-1])

        res = input("\nDo you want to continue? (Any key to continue or 'n' to stop interactive mode) ").lower()
        if res == "n":
            break
    
    # Model accuracy test
    print_flag = False
    test_data = read_file(test_data_filename)
    test_data = convert_data(test_data) 

    def model_accuracy_test(k):
            try:
                test_data_len = len(test_data)
                well_classified = 0

                for line in test_data:
                    tmp1 = line[1]
                    tmp2 = classify(k,line[0])

                    
                    if tmp1 == tmp2:    
                        well_classified=well_classified+1
                        print("classified",tmp1, "is actually", tmp2)
                    else:
                        print("    classified",tmp1, "is actually", tmp2 + "!")

                if well_classified > test_data_len:
                    print(f"{test_data_len} of {well_classified} are well classified for {k}")
                    res = test_data_len/well_classified*100
                else:
                    print(f"\n{well_classified} of {test_data_len} are well classified for k={k}")
                    res = well_classified/test_data_len*100
                print(f"Accuracy for k={k} is {res}%\n")

                return res
            except:
                print("\nError occured during the classification:\n")
                traceback.print_exc()

    if check_data(test_data) and dimention == len(train_data[0][0])+1:

        res = input("\nDo you want to test accuracy? (Any key to continue or 'n' to stop program) ").lower()
        if res != "n":
            if(check_data(test_data)):
                try:
                    k = int(input("Enter k: ").strip())
                    model_accuracy_test(k)
                except:
                    print("\nError occured during the classification:\n")
                    traceback.print_exc()
            
        # k-accuracy graph
        res = input("\nDo you want to show accuracy graph for k? (Any key to continue or 'n' to stop program) ").lower()
        if res != "n":
            k = int(input("Enter right k bound: ").strip())

            # x,y graph values
            x = list(range(k))

            y = []
            for i in range(k):
                y.append(model_accuracy_test(i))
            
            # graph description
            plt.plot(x,y)
            plt.xlabel("k")
            plt.ylabel("Accuracy (%)")
            plt.title("Accuracy graph")
            plt.show()
    
    else:
        print("Accuracy test and k-graph is not available because train or test data set has wrong format")
        print("All lines of test data have the same attributes number:", check_data(test_data))
        print("Test data attritutes number:", len(train_data[0][0])+1)
        print("Train data attributes number:", dimention)