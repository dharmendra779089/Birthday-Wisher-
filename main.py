from datetime import datetime  # Imports the datetime module to work with dates and times
import random                  # Required: Missing import needed for random.randint() to choose templates
import pandas                  # Imports pandas to handle CSV file reading and data structures
import smtplib                 # Imports smtplib to connect to email servers and send emails

# Capture the current local date and time
today = datetime.now()

# Create a tuple containing just the current month and day digits, e.g., (5, 23)
today_tuple = (today.month, today.day)

# Read the birthday records from the CSV file into a pandas DataFrame
data = pandas.read_csv("birthdays.csv")

# Create a dictionary via dictionary comprehension where the key is a (month, day) tuple 
# and the value is the corresponding row of data for that person
birthday_dict = {(data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()}

# Check if today's (month, day) matches any key inside our birthday dictionary
if today_tuple in birthday_dict:
    # Retrieve the row containing details (name, email, etc.) for today's birthday person
    birthday_person = birthday_dict[today_tuple]
    
    # Randomly pick one of three text letter templates from the letter_templates folder
    file_path = f"letter_templates/letter_{random.randint(1, 3)}.txt"
    
    # Open the selected letter template file securely using a 'with' block
    with open(file_path) as letter_file:
        contents = letter_file.read()  # Read the entire text file content into memory
        # Swap out the placeholder text [NAME] with the actual name of the birthday person
        contents = contents.replace("[NAME]", birthday_person["name"])

    # Establish a connection to the Google Gmail SMTP mail server (default port 587)
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()  # Upgrade the connection to secure, encrypted TLS mode
        # Authenticate with the mail server using your credentials
        connection.login(user=MY_EMAIL, password=MY_PASSWORD)
        
        # Dispatch the email containing the standardized subject line and customized letter body
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=birthday_person["email"],
            msg=f"Subject:Happy Birthday!\n\n{contents}"
        )
