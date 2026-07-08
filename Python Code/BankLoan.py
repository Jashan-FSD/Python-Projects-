
def main():

    print("\n------ Welcome to the Bank -------\n")

    while True:
        print("\nWhat would you like to do?")
        print("\n(1) ---> Loan")
        print("\n(2) ---> Exit")
        
        try:
            choice = int(input("\nChoose from the following option (1/2): "))
        except ValueError:
            print("\nInvalid Input. Please enter a valid number.")
            continue

        if choice == 1:
            try:
                loan = float(input("\nHow much Loan do you want to take: "))
                rate = float(input("\nHow much rate of interest do you want to Apply (1-20): "))
                
                if rate < 1 or rate > 20:
                    print("\nInvalid rate of interest. Please enter a value between 1 and 20.")
                    continue

                interest = (loan * rate) / 100
                print(f"\n----- Interest of {rate}% = {interest} -----")

                months = int(input("\n\nHow many months do you want to take the loan for (1 year = 12 months): "))

                emi = (((interest / 12) * months) + loan) / months
                print(f"\n----- Loan to Pay in {months} months is [ {emi:.2f} ] -----\n")

            except ValueError:
                print("\nInvalid Input. Please enter numeric values.")
                continue

        elif choice == 2:
            print("\nThank you for using our bank services. Goodbye!")
            break

        else:
            print("\nInvalid Input. Please try again...")

if __name__ == "__main__":
    main()
