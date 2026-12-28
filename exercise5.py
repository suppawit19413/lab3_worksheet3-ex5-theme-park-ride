height = float(input("Height (cm): "))

if height < 120:
    print("REJECTED - TOO SHORT")
else:
    heart_condition = int(input("Heart condition (1/0): "))
    if heart_condition == 1:
        print("REJECTED - HEART CONDITION")
    else:
        age = int(input("Age (years): "))
        photo = int(input("Photo (1/0): "))
        vip = int(input("VIP pass (1/0): "))

        if age < 12:
            ticket_price = 15
            photo_fee = 5
        elif age <= 64:
            ticket_price = 25
            photo_fee = 5
        else:
            ticket_price = 10
            photo_fee = 0

        if photo == 1:
            total = ticket_price + photo_fee
        else:
            total = ticket_price

        if vip == 1:
            total = 0

        print(f"APPROVED - Total: ${total}")
