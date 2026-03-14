import numpy as np 
import math

def main():
    Data = [6,7,8,9,10,11,12]
    Data_Mean = np.mean(Data)
    Sum = 0

    for x in Data:
        Sum = (x - Data_Mean)**2  + Sum

    Variance = Sum / len(Data)
    print("Variance is : ",Variance)

    Standard_Deviation = np.sqrt(Variance)
    print("Standard Deviation is : ",Standard_Deviation)

if __name__=="__main__":
    main()