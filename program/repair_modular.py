def repair_result(repaired, checked, paid):
    if repaired == 0:
        return "WAIT_REPAIR"
    if checked == 0:
        return "WAIT_CHECK"
    if paid == 0:
        return "WAIT_PAYMENT"
    return "ISSUE"


def issue(issued, cancelled, repaired, checked, paid):
    if issued == 1:
        return "ALREADY_ISSUED"
    if cancelled == 1:
        return "RETURN_NO_REPAIR"
    return repair_result(repaired, checked, paid)


if __name__ == "__main__":
    issued = int(input("Issued 0/1: "))
    cancelled = int(input("Cancelled 0/1: "))
    repaired = int(input("Repaired 0/1: "))
    checked = int(input("Checked 0/1: "))
    paid = int(input("Paid 0/1: "))
    result = issue(issued, cancelled, repaired, checked, paid)
    print(result)
