
def calculate_claim_amount(deductible, amount,percentage):
    eligible_amount = amount - deductible
    if eligible_amount > amount :
        eligible_amount = 0
    ins_payment = eligible_amount * (percentage/100)
    customer_payment = amount - ins_payment

    claim_Summary = {
        "Claim Amount": amount, 
        "Deductible": deductible,
        "Percentage": percentage,
        "Insurance Payment": ins_payment,
        "Customer Payment": customer_payment,
        "Eligible Amount": eligible_amount
    }
    
    return claim_Summary

def getclaim_amount():
   amount = float(input("Enter claim amount: "))
   if amount<0 :
         print("Claim amount cannot be negative")
         return getclaim_amount()
   return amount



def main():
   user_main_menu()

def user_main_menu():
    claims = []
    while True:
        print("=== CLAIM SYSTEM ===")
        print("1. New Claim")
        print("2. View Claim History ")
        print("3. Statistics")
        print("4. Exit")
        print("\n")
        user_option=int(input("Please select an option (1-4): "))
        
        if user_option==1:
            claim_summary = calculate_claimamount()
            claims.append(claim_summary)
        elif user_option==2 :
            if len(claims)==0:
                print("No claims found")
            else:
                for claim in claims:
                    print("Claim #:", claims.index(claim)+1)
                    for key, value in claim.items():
                        print(f"  {key}: {value}")
        elif user_option==3:
            if len(claims)==0:
                print("No claims found")
            else:
                total_claims, total_claimamount, total_insurance_payment = calculate_statistics(claims)
                print(f"Total Claims: {total_claims}")
                print(f"Total Claim Amount: {total_claimamount}")
                print(f"Total Insurance Payment: {total_insurance_payment}")
        elif user_option==4:
            print("Exiting the program.")
            return
    
def calculate_claimamount() :
    deductible = float(input("Enter deductible amount: "))
    amount = getclaim_amount()
    percentage = float(input("Enter insurance coverage percentage: "))
    claim_summary= calculate_claim_amount(deductible, amount, percentage)
    for key,value in claim_summary.items():
      print(f"{key}: {value}")
    return claim_summary

def calculate_statistics(claims):
    total_claims = len(claims)
    total_claimamount = 0
    for claim in claims:
        total_claimamount += claim["Claim Amount"]
        total_insurance_payment += claim["Insurance Payment"]
    return total_claims, total_claimamount,total_insurance_payment

main()