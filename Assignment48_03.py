from sklearn.preprocessing import StandardScaler

def main():
    Data = [
            [25,20000],
            [30,40000],
            [35,80000]
           ]

    scaler = StandardScaler()

    Data_Scaled = scaler.fit_transform(Data)

    print("Scaled Dataset is : ")
    print(Data_Scaled)


if __name__=="__main__":
    main()