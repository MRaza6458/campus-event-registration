# Collecting Registration Information
participantName = input("Please enter your name: ")
participantType = input('Enter s for student, e for employee, or g for guest: ')
registrationDay = int(input('Enter your registration day (1-7): '))
workshopSelection = input('Attend the optional workshop (y/n)? ')
eveningSelection = input('Attend the evening session (y/n)? ')

# Determine the Base Registration Fee
if participantType == 's':
    baseRegistrationfee = 45.00
    participanttypeName = 'Student'
elif participantType == 'e':
    baseRegistrationfee = 70.00
    participanttypeName = 'Employee'
else :
    baseRegistrationfee = 95.00
    participanttypeName = 'Guest'

# Determine the Early-Registration Discount
if participantType == 's' and registrationDay <= 2:
    earlyRegistrationdiscount = baseRegistrationfee * 0.20
elif participantType == 'e' and registrationDay <= 3:
    earlyRegistrationdiscount = baseRegistrationfee * 0.10
else :
    earlyRegistrationdiscount = 0.00

# Determine the Workshop Fee
if workshopSelection == 'y':
    workshopFee = 30.00
elif workshopSelection == 'n':
    workshopFee = 0.00

# Determine the Evening Parking Fee
if eveningSelection == 'y' and workshopSelection == 'y' and (participantType == 's' or participantType == 'e'):
    eveningFee = 0.00
elif eveningSelection == 'y':
    eveningFee = 12.00
else:
    eveningFee = 0.00

# Calculate the Final Registration Cost
finalRegistrationcost = baseRegistrationfee - earlyRegistrationdiscount + workshopFee + eveningFee

# Determine the Registration Category
if finalRegistrationcost <= 60:
    registrationCategory = 'Budget Registration'
elif finalRegistrationcost >60 and finalRegistrationcost <=100:
    registrationCategory = 'Standard Registration'
else:
    registrationCategory = 'Premium Registration'

# Outputs
print()
print('Participant:',participantName)
print('Participant type:',participanttypeName)
print('Base registration fee: $', format(baseRegistrationfee,'.2f'))
print('Early-registration discount: $', format(earlyRegistrationdiscount, '.2f'))
print('Workshop fee: $', format(workshopFee, '.2f'))
print('Evening parking fee: $', format(eveningFee, '.2f'))
print('Final registration cost: $', format(finalRegistrationcost, '.2f'))
print('Registration category:',registrationCategory)
