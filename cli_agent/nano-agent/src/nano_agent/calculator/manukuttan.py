from datetime import datetime

def calculate_age(name, dob):
    today = datetime.today()
    dob = datetime.strptime(dob, '%Y-%m-%d')
    age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
    print(f'Hello {name}, your current age is {age} years.')