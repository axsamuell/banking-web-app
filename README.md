# banking-web-app
A mock online banking app I built in Python during my Programming Module, this was in my first year studying BSc Networks and Cybersecurity at Northumbria University. All data is made up and no real money is involved.

[View the code](mybankapp2.py) 

## Features
 - Login, Logout, Register and Reset your password
 - View current and savings accounts and your recent transactions too
 - Choose or add a new payee, with the option to send them money too
 - Go through Loans, Mortgages and credit cards

 ## Built with
 - Python and [PyWebIO](https://github.com/pywebio/PyWebIO), with some inline HTML and CSS for the header.

 ## Run it
 ```bash
pip install -r requirements.txt
python mybankapp2.py
```
Then you can go to http://localhost:8080 and log in with the demo account: "Adebayo" / "pass123".

## Screenshots
<img width="940" height="575" alt="image" src="https://github.com/user-attachments/assets/39020489-64e0-49da-bbfb-984578456492" />
<img width="940" height="617" alt="image" src="https://github.com/user-attachments/assets/d71b8e15-6a97-44e2-8821-8fe460548275" />
<img width="940" height="581" alt="image" src="https://github.com/user-attachments/assets/25c4e7ee-16b0-4f98-aa35-da69c1a54f42" />
<img width="940" height="616" alt="image" src="https://github.com/user-attachments/assets/4b6e864d-e211-460d-96fb-35e2cec87ee6" />
<img width="940" height="618" alt="image" src="https://github.com/user-attachments/assets/aa943ae1-3de1-4121-a91e-6bc61a03dfd7" />
<img width="940" height="565" alt="image" src="https://github.com/user-attachments/assets/c1409ff1-bf23-4ad4-85b9-074fba63201a" />
<img width="940" height="598" alt="image" src="https://github.com/user-attachments/assets/d20830a3-a6cd-4440-9054-a6d731d2eb8a" />
<img width="940" height="593" alt="image" src="https://github.com/user-attachments/assets/780437e9-35dc-4400-af91-26416a994821" />
<img width="940" height="622" alt="image" src="https://github.com/user-attachments/assets/fccc094e-c69d-4e09-95cd-0188e6e0773b" />
<img width="940" height="555" alt="image" src="https://github.com/user-attachments/assets/ef07bf11-b02a-4202-a653-55d8a11e6d8b" />
<img width="940" height="617" alt="image" src="https://github.com/user-attachments/assets/20c377d9-aa24-4923-bfac-c62ea8f9f79e" />
<img width="940" height="617" alt="image" src="https://github.com/user-attachments/assets/9a3e3d10-6287-449a-8a66-4e14aec1b13b" />
<img width="940" height="617" alt="image" src="https://github.com/user-attachments/assets/89f4e830-8216-4118-89fa-6bf857cbe046" />
<img width="940" height="616" alt="image" src="https://github.com/user-attachments/assets/d758245b-5d91-41d9-9615-49ebd796b700" />
<img width="940" height="612" alt="image" src="https://github.com/user-attachments/assets/476c967b-cc11-4d87-b140-2fb7254b26c4" />


## What did I leanr?
- I learned how to model users, accounts and transactions with nested dictionaries and lists.
- Using classes and inheritance, with "Mortgage" and "CreditCard" built on a shared "Product" class.
- Splitting an app into functions and reusing code, for example, the page header.
- Handling button clicks with lambdas, including capturing loop values correctly.
- Validating logins and matching password confirmations.

## The limitations of my work and what I have to improve
In reality, this is a learning project and it is not secure enough for real life use.
- Passwords are stored as plain text; they should be salted and hashed.
- Anyone who knows a username can reset that account's password.
- The logged-in user is one global variable, hence, sessions are not kept separate.
- Payments don't usually result into an updated balance, neither do they check the user's balance.
- Payee details and amounts aren't properly validated
- Data is also lost when the app restarts.











 
