print(*50 * "*")
print("Welcome to the Data Analyzer and Transformer system")
print(*50 * "*")

while True:
    print("Main Menu:")
    print("1.Input Data")
    print("2. Display Data summary (Built-in Functions)")
    print("3.Calculate Factorial (Recursion)")
    print("4.Filter Data by Threshold (Lambda Function)")
    print("5.Sort Data")
    print("6.Display Dataset Statestics (Return Multiple values)")
    print("7.exit program") 
    
    
    choice =int(input("Enter your choice:"))
    
    if choice == 1:
        A=[]
        arr = input("Enter the data separated by commas: ")
        Arr = [int(x) for x in arr.split(",")]
        print(Arr)
        print("Data is stored successfully.")
        
        
    if choice == 2:
        if 'Arr' in locals():
            print("Data Summary:")
            print("Minimum:", min(Arr))
            print("Maximum:", max(Arr))
            print("Sum:", sum(Arr))
            print("Average:", sum(Arr) / len(Arr))
        else:
            print("No data available. Please input data first.")
            
            
    if choice == 3:
        if 'Arr' in locals():
            def factorial(n):
                if n == 0 or n == 1:
                    return 1
                else:
                    return n * factorial(n - 1)

            for num in Arr:
                print(f"Factorial of {num} is {factorial(num)}")
        else:
            print("No data available. Please input data first.")
            
            
    if choice == 4:
        if 'Arr' in locals():
            threshold = int(input("Enter the threshold value: "))
            filtered_data = list(filter(lambda x: x > threshold, Arr))
            print("Filtered Data:", filtered_data)
        else:
            print("No data available. Please input data first.")
    if choice == 5:
        if 'Arr' in locals():
            sorted_data = sorted(Arr)
            print("Sorted Data:", sorted_data)
        else:
            print("No data available. Please input data first.")
    if choice == 6:
        if 'Arr' in locals():
            minimum = min(Arr)
            maximum = max(Arr)
            total = sum(Arr)
            average = total / len(Arr)
            print("Dataset Statistics:")
            print("Minimum:", minimum)
            print("Maximum:", maximum)
            print("Sum:", total)
            print("Average:", average)
        else:
            print("No data available. Please input data first.")
            
    if choice == 7:
        print("Exiting the program. Goodbye!")
        break
        
    