from datetime import date

# Class to store information about a Poya Day
class PoyaDay:
    def __init__(self, year, month, day, name, significance):
        self.date = date(year, month, day)
        self.name = name
        self.significance = significance


 # Define how the object will be displayed when printed
    def __str__(self):
        return f"{self.date} - {self.name} ({self.significance})"



# Function to return a list of Poya days
def get_poya_days():
    poya_list = [
        PoyaDay(2026, 1, 13, "Duruthu Poya", "First Poya of the year"),
        PoyaDay(2026, 2, 12, "Navam Poya", "Commemorates important Buddhist events"),
        PoyaDay(2026, 3, 14, "Madin Poya", "Buddha visits his father"),
    ]
    return poya_list

# Function to check if a given date is a public holiday (Poya day)
def is_public_holiday(year, month, day):
    check_date = date(year, month, day)
    for poya in get_poya_days():  
        if poya.date == check_date:   
            return True
    return False  


# Function to find the next upcoming Poya day
def get_next_poya():
    today = date.today()
    for poya in get_poya_days():
        if poya.date >= today:
            return poya
    return None


print("Poya Days in 2026:")
for poya in get_poya_days():
    print(poya)


year, month, day = (2026, 2, 12)  

if is_public_holiday(year, month, day):
    print(f"{year}-{month}-{day} is a Public Holiday (Poya Day).")
else:
    print(f"{year}-{month}-{day} is not a Public Holiday.")
