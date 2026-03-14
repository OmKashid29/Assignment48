from sklearn.preprocessing import StandardScaler

def EucildeanDistance(d,New_Point):
    return ((d[0] - New_Point[0])**2 + (d[1] - New_Point[1])**2)

def main():
    Data = [
            [25,20000],
            [30,40000],
            [35,80000]
           ]
    
    New_Point = [40,50000]

    print("Before scaling : ")

    for d in Data:
        Distance = EucildeanDistance(d,New_Point)
        print(Distance)

    scaler = StandardScaler()

    Data_Scaled = scaler.fit_transform(Data)

    print("Scaled Dataset is : ")
    print(Data_Scaled)

    print("After scaling : ")

    for d in Data_Scaled:
        Distance = EucildeanDistance(d,New_Point)
        print(Distance)

if __name__=="__main__":
    main()