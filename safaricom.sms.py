sms = "UDPJ234RNM Confirmed. Ksh25,500.00 sent to SAMANTHA TAMBA 0712345678 on 27/4/26 at 11:30AM. New M-PESA balance is Ksh57,600.00."

# 1. Extraction of Transaction Code from the beginning of the SMS
mpesa_code = sms.split()[0]

# 2. Extraction of Amount Sent from the sms this is by finding the substring "Ksh" and then looking for the " sent" substring to determine the amount sent.  
start_amount = sms.find("Ksh") + 3
end_amount = sms.find(" sent")
amount_str = sms[start_amount:end_amount].replace(",", "")
amount = float(amount_str)


# 3. Extracting Phone Number from the sms. 
end_phone = sms.find(" on ")
start_phone = end_phone - 10
phone_number = sms[start_phone:end_phone]   


# 4. Extract New Balance from the sms. 
balance_label = "balance is Ksh"
start_bal = sms.find(balance_label) + len(balance_label)
end_bal = sms.find(".", start_bal) 
balance_str = sms[start_bal:end_bal].replace(",", "")
balance = float(balance_str)


# Printing the information that was extracted from the SMS.
print(("Transaction Code:"),mpesa_code)
print(("Amount Sent:"),amount)
print(("Recipient Phone:"),phone_number)
print(("New Balance:"),balance)