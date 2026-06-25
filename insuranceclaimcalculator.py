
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
   deductible = float(input("Enter deductible amount: "))
   amount = getclaim_amount()
   percentage = float(input("Enter insurance coverage percentage: "))
   claim_summary= calculate_claim_amount(deductible, amount, percentage)
   for key,value in claim_summary.items():
      print(f"{key}: {value}")

main()