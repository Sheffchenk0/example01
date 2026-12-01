issued = int(input("Issued 0/1: "))
cancelled = int(input("Cancelled 0/1: "))
repaired = int(input("Repaired 0/1: "))
checked = int(input("Checked 0/1: "))
paid = int(input("Paid 0/1: "))
if issued == 1:
    result = "ALREADY_ISSUED"
else:
    if cancelled == 1:
        result = "RETURN_NO_REPAIR"
    else:
        if repaired == 0:
            result = "WAIT_REPAIR"
        else:
            if checked == 0:
                result = "WAIT_CHECK"
            else:
                if paid == 0:
                    result = "WAIT_PAYMENT"
                else:
                    result = "ISSUE"
print(result)
