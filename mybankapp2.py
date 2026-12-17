from pywebio.input import input_group, input, PASSWORD, TEXT, actions, NUMBER
from pywebio.output import (put_success, put_error, put_markdown,
                            put_buttons, clear, put_html, put_table)
from pywebio import start_server

app_owner = "Adebayo Samuel Adedeji"
student_id = int(00000000)
print(app_owner)
print(student_id)
# test/mock data for the web app
# USERS is a nested dictionary. Each user has a password and a set of accounts.
# every account has a name, balance, and a list of transaction dictionaries.
USERS = {
    "Adebayo": {
        "password": "pass123",
        "accounts": {
            "ACC001": {
                "name": "Current Account",
                "account_number": "12345678",
                "sort_code": "20-76-12",
                "balance": 1200.50,
                "transactions": [
                    {"date": "05/12/2025", "description": "Lidl", "amount": -45.20},
                    {"date": "05/01/2026", "description": "Salary", "amount": 1500.00},
                    {"date": "15/01/2026", "description": "Netflix", "amount": -12.99},
                ]
            },
            "ACC002": {
                "name": "Savings Account",
                "account_number": "87654321",
                "sort_code": "20-15-96",
                "balance": 3400.00,
                "transactions": [
                    {"date": "18/01/2026", "description": "Transfer in", "amount": 500.00},
                    {"date": "25/02/2026", "description": "Transfer out", "amount": -700.00},
                ]
            }
        }
    }
}


class Product:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def get_summary(self):
        return f"{self.name}: {self.description}"


# Mortgage subclass, morgage will inherit from Product class
class Mortgage(Product):
    def __init__(self, name, interest_rate, max_amount, duration, description):
        # we're calling the Parent Product __init__ here
        super().__init__(name, description)
        self.interest_rate = interest_rate
        self.max_amount = max_amount
        self.duration = duration


class CreditCard(Product):
    def __init__(self, name, credit_limit, interest_rate, features, description):
        super().__init__(name, description)
        self.credit_limit = credit_limit
        self.interest_rate = interest_rate
        self.features = features


# this section below will hold mock data for my bank's products
MORTGAGES = [
    Mortgage("Varying Rate Mortgage", "5.9% APR", "£500,000", "2 to 25 years",
             "Your rate can go up or down in line with the Bank of England base rate."),
    Mortgage("Fixed Rate Mortgage", "7.6%", "£250,000", "5 to 15 years",
             "Your interest stays the same for the agreed term, which gives you predictable payments per month."),
    Mortgage("The Help 2 Buy", "4.2% APRR", "£300,000", "1 to 10 years",
             "Nü's newly designed system for first-time property buyers, with a compulsory 5% deposit.")
]

CREDIT_CARDS = [
    CreditCard("Nü Standard Card", "£2,500", "20% APR", "No yearly costs, contactless payments.",
               "A simple card that can be used everyday, no stress."),
    CreditCard("Nü Rewards Card", "£5,500", "23% APR", "Cashback on purchases, travel insurance..",
               "You get to earn rewards on every purchase you make.")

]
# this section is to track who is logged in. None means nobody is logged in yet
current_user = None


#  header function that can be reused inorder to avoid repetition
def put_header():
    put_html("""
        <div style="
            background: linear-gradient(135deg, #0a2540, #1a6b5a);
            padding: 40px 20px;
            text-align: center;
            border-radius: 0 0 30px 30px;
            margin-bottom: 20px;
        ">
            <h1 style="color: #63e6be; font-size: 2.5em; margin: 0; letter-spacing: -1px;">
                Nü Bank
            </h1>
            <p style="color: rgba(255,255,255,0.7); margin: 8px 0 0; font-size: 1em;">
                Banking, rethought.
            </p>
        </div>
    """)


# login
def login_app():
    # making use of global because allows us to modify current_user defined at the top of the file
    global current_user

    put_header()
    put_markdown("### Welcome back! Please sign in.")

    put_buttons(
        ["Forgot Password?", "Register"],
        onclick=[forgot_password, register]
    )

    data = input_group("", [
        input("Username", name="username", type=TEXT, required=True,
              placeholder="Enter your username"),
        input("Password", name="password", type=PASSWORD, required=True,
              placeholder="Enter your password"),
        actions("", name="action", buttons=["Log In"]),
    ])

    # to check if username exists, then check the password
    if data["username"] in USERS and USERS[data["username"]]["password"] == data["password"]:
        current_user = data["username"]
        put_success(f"Welcome back, {current_user}! Taking you to your accounts...")
        clear()
        accounts_home()
    else:
        put_error("Wrong username or password. Please try again.")


# Accounts Home
def accounts_home():
    # if not logged in, stop here and redirect user back to login page
    if current_user is None:
        put_error("You are not logged in.")
        put_buttons(["Back to Login"], xx=[lambda: (clear(), login_app())])
        return

    put_header()
    put_markdown(f"### Hello there, {current_user} ")
    put_markdown("---")
    put_markdown("## Your Accounts")

    # Retrieve the logged-in user's accounts
    user_accounts = USERS[current_user]["accounts"]

    # this is the accounts table, header row first, then one row per account
    table_data = [["Account Name", "Account Number", "Sort Code", "Balance"]]
    for code, details in user_accounts.items():
        table_data.append([
            details["name"],
            details["account_number"],
            details["sort_code"],
            f"£{details['balance']:.2f}"  # :.2f ensures 2 decimal places
        ])
    put_table(table_data)

    put_markdown("---")
    put_markdown("### View an account:")

    # A button per account — lambda code=code captures each code in the loop
    put_buttons(
        [details["name"] for details in user_accounts.values()],
        onclick=[lambda code=code: (clear(), account_summary(code)) for code in user_accounts.keys()]
    )

    put_markdown("---")
    # making the home button takes users back to accounts home, the first page after login
    put_buttons(
        ["Home", "Payments", "Products"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), products()),
        ]
    )


# account summary
def account_summary(account_code):
    # fetching the specific account by its account code
    account = USERS[current_user]["accounts"][account_code]

    put_header()
    put_markdown(f"## {account['name']}")
    put_markdown(f"###  Current Balance: £{account['balance']:.2f}")
    put_markdown("---")
    put_markdown("### Recent Transactions")

    # organizing the transactions table
    transaction_data = [["Date", "Description", "Amount"]]
    for t in account["transactions"]:
        # negative amounts should get a minus symbol, positive get a plus symbol
        if t["amount"] < 0:
            amount_str = f"-£{abs(t['amount']):.2f}"
        else:
            amount_str = f"+£{t['amount']:.2f}"
        transaction_data.append([t["date"], t["description"], amount_str])

    put_table(transaction_data)

    put_markdown("---")
    # Home button takes users back to accounts_home, the first page after login
    put_buttons(
        ["Home", "Payments", "Products"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), products()),
        ]
    )


# Products (placeholder)
def products():
    # this here is to make sure whoever is able to view this page is a logged in user
    if current_user is None:
        put_error("Hello there, You are not logged in.")
        put_buttons(["Go Back to Login"], xx=[lambda: (clear(), login_app())])
        return
    put_header()
    put_markdown("## Products")
    put_markdown(f"What are you interested in, {current_user}")
    put_markdown("---")

    ## each button below is representing each product
    put_buttons(["Loans", "Mortgages", "Credit Cards"],
                onclick=[
                    lambda: (clear(), loans()),  # takes user to loan page
                    lambda: (clear(), mortgages()),  # takes user to mortgage page
                    lambda: (clear(), credit_cards())  # takes user to credit cards page too
                ]
                )

    put_markdown("---")
    # the 3 bottom buttons that must show on all pages as usual
    put_buttons(
        ["Home", "Payments", "Log Out"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), logout())
        ]
    )


# this page below is to allow the current user view available loans
def loans():
    put_header()
    put_markdown("### Loans")
    put_markdown("---")
    put_markdown("### Loans Options")

    put_table([
        ["Loan Type", "Interest Rate", "Maximum Amount", "Duration"],
        ["Personal Loan", "6.7% APR", "£30,000", "2 to 7 years"],
        ["Car Loan", "5.4% APR", "£50,000", "1 to 5 years"],
        ["Student Loan", "4.9% APR", "£100,000", "2 to 10 years"],
    ])

    put_markdown("---")
    put_markdown("### Information regarding our Loans")
    put_markdown("""
A loan is usually a sum of money that you borrow and agree to pay
back over a set period of time, with interest added to the due amount.

At Nü Bank, all of our loans come with fixed interest rates, which means
your monthly repayments stay the same for the entire duration.
There are no hidden fees and you can repay early at no extra cost.

To apply for a Nü Loan, speak to one of our advis-ors or visit your
nearest branch.
""")

    put_markdown("---")
    put_buttons(
        ["Home", "Payments", "Log Out"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), logout()),
        ])


def mortgages():
    put_header()
    put_markdown("## Mortgages")
    put_markdown("---")
    put_markdown("### Our Mortgage Options")

    # building the table using object attributes
    table_data = [["Mortgage Type", "Interest Rate", "Maximum Amount", "Duration"]]
    for m in MORTGAGES:
        table_data.append([m.name, m.interest_rate, m.max_amount, m.duration])
    put_table(table_data)

    put_markdown("---")
    put_markdown("### Information regarding our Mortgages")

    # get_summary() is inherited from the Product base class
    for m in MORTGAGES:
        put_markdown(f"**{m.name}** — {m.description}")

    put_markdown("---")
    put_buttons(
        ["Home", "Payments", "Log Out"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), logout())
        ]
    )


def credit_cards():
    put_header()
    put_markdown("## Credit Cards")
    put_markdown("---")
    put_markdown("### Credit Card Options")

    # build the table using object attributes
    table_data = [["Card Type", "Credit Limit", "Interest Rate", "Features"]]
    for c in CREDIT_CARDS:
        table_data.append([c.name, c.credit_limit, c.interest_rate, c.features])
    put_table(table_data)

    put_markdown("---")
    put_markdown("### Information regarding our Credit Cards")

    for c in CREDIT_CARDS:
        put_markdown(f"**{c.name}** — {c.description}")

    put_markdown("---")
    put_buttons(
        ["Home", "Payments", "Log Out"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), logout())
        ]
    )


# logout section button
def logout():
    global current_user
    current_user = None  # clear the session
    put_success("You have been logged out successfully.")
    put_buttons(["Back to Login"], xx=[lambda: (clear(), login_app())])


# forgot password section
def forgot_password():
    clear()
    put_header()
    put_markdown("### Reset your password")
    put_markdown("Enter your username and we'll sort you out.")

    data = input_group("", [
        input("Username", name="username", type=TEXT, required=True),
        input("New Password", name="new_password", type=PASSWORD, required=True),
        input("Confirm Password", name="confirm", type=PASSWORD, required=True),
    ])

    if data["username"] not in USERS:
        put_error("Username not found.")
        return

    if data["new_password"] != data["confirm"]:
        put_error("Passwords do not match. Please try again.")
        return

    # updating the password by adding it to the nested dictionary
    USERS[data["username"]]["password"] = data["new_password"]
    put_success("Password reset successfully! You can now log in.")
    put_buttons(["Back to Login"], xx=[lambda: (clear(), login_app())])


# register as a new user
def register():
    clear()
    put_header()
    put_markdown("### Create your account")

    data = input_group("", [
        input("First Name", name="fname", type=TEXT, required=True),
        input("Last Name", name="lname", type=TEXT, required=True),
        input("Email", name="email", type=TEXT, required=True),
        input("Username", name="username", type=TEXT, required=True),
        input("Password", name="password", type=PASSWORD, required=True),
        input("Confirm Password", name="confirm", type=PASSWORD, required=True),
    ])

    if data["username"] in USERS:
        put_error("That username is already taken. Please choose another.")
        return

    if data["password"] != data["confirm"]:
        put_error("Passwords do not match. Please try again.")
        return

    # a new user added with empty accounts dictionary
    USERS[data["username"]] = {
        "password": data["password"],
        "accounts": {}
    }

    put_success(f"Welcome to Nü Bank, {data['fname']}! Your account is ready.")
    put_buttons(["Back to Login"], xx=[lambda: (clear(), login_app())])


# this is my mock list of payees, stored as a list of dictionaries
PAYEES = [
    {"name": "Daniel Akanni", "bank": "Barclays", "account_number": "10223644", "sort_code": "20-00-01"},
    {"name": "Al-Amin Olaniyan", "bank": "HSBC", "account_number": "95660788", "sort_code": "40-08-02"},
    {"name": "Adaora Nwosu", "bank": "Lloyds", "account_number": "79047766", "sort_code": "30-10-03"},
    {"name": "David Abati", "bank": "Revolut", "account_number": "48330211", "sort_code": "10-07-04"},
    {"name": "Valerie Onyeagu", "bank": "Santander", "account_number": "32344303", "sort_code": "09-01-05"},
]


# Payments page — shows list of existing payees and option to add a new one
def payments():
    if current_user is None:
        put_error("You are not currently logged in.")
        put_buttons(["Back to Login"], xx=[lambda: (clear(), login_app())])
        return

    put_header()
    put_markdown("## Payments")
    put_markdown("---")

    # buttons to add new payees and select payee to send money to
    put_buttons(["Add New Payee"], xx=[lambda: (clear(), add_new_payee())])

    put_markdown("### Select Payee")

    # this section is to display each payee as a button, so if
    # a payee is clicked, web app takes user to the payment amount screen
    put_buttons(
        [payee["name"] for payee in PAYEES],
        onclick=[lambda p=payee: (clear(), select_payee(p)) for payee in PAYEES]
    )

    put_markdown("---")
    put_buttons(
        ["Home", "Payments", "Products"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), products()),
        ]
    )


# this section is for the use to select the Payee
# and it also shows the  chosen payee details and asks for amount to send
def select_payee(payee):
    put_header()
    put_markdown("## Select Payee")
    put_markdown("---")
    put_markdown(f"**Payee Name:** {payee['name']}")
    put_markdown(f"**Bank:** {payee['bank']}")
    put_markdown(f"**Account Number:** {payee['account_number']}")
    put_markdown(f"**Sort Code:** {payee['sort_code']}")
    put_markdown("---")
    put_markdown("### Enter Amount")

    # this section lets the user enters the amount they want to send
    data = input_group("", [
        input("Amount (£)", name="amount", type=NUMBER, required=True,
              placeholder="0.00"),
    ])

    # cancel lets user go back to payments, whilst submit processes the payment
    put_buttons(
        ["Cancel", "Submit"],
        onclick=[
            lambda: (clear(), payments()),
            lambda: (clear(), payment_success(payee, data["amount"]))
        ]
    )


# payment success, comes with confirmation screen shown after a payment is submitted
def payment_success(payee, amount):
    put_header()
    put_markdown("## Payment Success")
    put_markdown("---")
    put_success(f"Your payment of £{float(amount):.2f} to {payee['name']} was successful.")
    put_markdown("---")
    put_buttons(
        ["Home", "Payments", "Products"],
        onclick=[
            lambda: (clear(), accounts_home()),
            lambda: (clear(), payments()),
            lambda: (clear(), products()),
        ]
    )


# this section shows a form to add a New Payee
# the new payee is then added to the PAYEES list
def add_new_payee():
    put_header()
    put_markdown("## Add New Payee")
    put_markdown("---")

    data = input_group("", [
        input("Payee Name", name="name", type=TEXT, required=True),
        input("Bank", name="bank", type=TEXT, required=True),
        input("Account Number", name="account_number", type=TEXT, required=True),
        input("Sort Code", name="sort_code", type=TEXT, required=True),
    ])

    # add the new payee to the PAYEES list as a dictionary
    PAYEES.append({
        "name": data["name"],
        "bank": data["bank"],
        "account_number": data["account_number"],
        "sort_code": data["sort_code"],
    })

    clear()
    new_payee_added(data["name"])


# New Payee Added — confirmation screen after adding a payee
def new_payee_added(name):
    put_header()
    put_markdown("## New Payee Added")
    put_markdown("---")
    put_success(f"{name} has been added to your payees successfully.")
    put_markdown("---")
    put_buttons(
        ["Back to Payments"],
        onclick=[lambda: (clear(), payments())]
    )


# time to run the code
if __name__ == "__main__":
    start_server(login_app, port=8080, debug=True)