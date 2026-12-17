# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

'''In this lab, you will build a simple budget app that tracks spending in different categories and can show the relative spending percentage on a graph.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should have a Category class that accepts a name as the argument.

The Category class should have an instance attribute ledger that is a list, and contains the list of transactions.

The Category class should have the following methods:

A deposit method that accepts an amount and an optional description. If no description is given, it should default to an empty string. The method should append an object to the ledger list in the form of {'amount': amount, 'description': description}.
A withdraw method that accepts an amount and an optional description (default to an empty string). The method should store in ledger the amount passed in as a negative number, and should return True if the withdrawal succeeded and False otherwise.
A get_balance method that returns the current category balance based on ledger.
A transfer method that accepts an amount and another Category instance, withdraws the amount with description Transfer to [Destination], deposits it into the other category with description Transfer from [Source], where [Destination] and [Source] should be replaced by the name of destination and source categories. The method should return True when the transfer is successful, and False otherwise.
A check_funds method that accepts an amount and returns False if it exceeds the balance or True otherwise. This method must be used by both the withdraw and transfer methods.
When a Category object is printed, it should:

Display a title line of 30 characters with the category name centered between * characters.
List each ledger entry with up to 23 characters of its description left-aligned and the amount right-aligned (two decimal places, max 7 characters).
Show a final line Total: [balance], where [balance] should be replaced by the category total.
You should have a function outside the Category class named create_spend_chart(categories) that takes a list of categories and returns a bar-chart string. To build the chart:

Start with the title Percentage spent by category.
Calculate percentages from withdrawals only and not from deposits. The percentage should be the percentage of the amount spent for each category to the total spent for all categories (rounded down to the nearest 10).
Label the y-axis from 100 down to 0 in steps of 10.
Use o characters for the bars.
Include a horizontal line two spaces past the last bar.
Write category names vertically below the bar.
This function will be tested with up to four categories.
Tests:
Test:1. The deposit method should create a specific object in the ledger instance variable.
Test:2. Calling the deposit method with no description should create a blank description.
Test:3. The withdraw method should create a specific object in the ledger instance variable.
Test:4. Calling the withdraw method with no description should create a blank description.
Test:5. The withdraw method should return True if the withdrawal took place.
Test:6. After calling food.deposit(900, 'deposit') and food.withdraw(45.67, 'milk, cereal, eggs, bacon, bread'), food.get_balance() should return 854.33.
Test:7. Calling the transfer method on a category object should create a specific ledger item in that category object.
Test:8. The transfer method should return True if the transfer took place.
Test:9. Calling transfer on a category object should reduce the balance in the category object.
Test:10. The transfer method should increase the balance of the category object passed as its argument.
Test:11. The transfer method should create a specific ledger item in the category object passed as its argument.
Test:12. The check_funds method should return False if the amount passed to the method is greater than the category balance.
Test:13. The check_funds method should return True if the amount passed to the method is not greater than the category balance.
Test:14. The withdraw method should return False if the withdrawal didn't take place.
Test:15. The transfer method should return False if the transfer didn't take place.
Test:16. Printing a Category instance should give a different string representation of the object.
Test:17. The title at the top of the create_spend_chart chart should say Percentage spent by category.
Test:18. The create_spend_chart chart should have correct percentages down the left side.
Test:19. The height of each bar on the create_spend_chart chart should be rounded down to the nearest 10.
Test:20. create_spend_chart should count withdrawals made by transfer as spending.
Test:21. Each line in the create_spend_chart chart should have the same length. Bars for different categories should be separated by two spaces, with two additional spaces after the final bar.
Test:22. create_spend_chart should correctly show a horizontal line below the bars, using three - characters for each category and extending two characters past the final bar.
Test:23. The create_spend_chart chart should not have a newline character at the end.
Test:24. The create_spend_chart chart should have each category name written vertically below the bar. Each line should have the same length, each category should be separated by two spaces, with two additional spaces after the final category.
Test:25. create_spend_chart should return a different chart representation. Check that all spacing is exact. Open your browser console with F12 for more details.'''

# ---------------------------------------------------------------------------
# Category class: represents a budget category and its transaction ledger
# ---------------------------------------------------------------------------
class Category:
    # Initialize the category with a name and an empty list of transactions
    def __init__(self,name):
        self.name = name
        self.ledger = []
    
    # -----------------------------------------------------------------------
    # Add a positive deposit entry to the ledger
    # -----------------------------------------------------------------------
    def deposit(self,amount,description = ''):
        self.ledger.append({'amount': amount, 'description': description})
    
    # -----------------------------------------------------------------------
    # Record a withdrawal as a negative amount if sufficient funds exist
    # -----------------------------------------------------------------------
    def withdraw(self,amount,description = ''):
        if not self.check_funds(amount):
            return False
        else:
            self.ledger.append({'amount': -amount, 'description': description})
            return True

    # -----------------------------------------------------------------------
    # Calculate the current balance by summing all amounts in the ledger
    # -----------------------------------------------------------------------
    def get_balance(self):
        total = 0
        for entry in self.ledger:
            total += entry['amount'] 
        return total
    
    # -----------------------------------------------------------------------
    # Transfer funds from this category to another Category instance
    # -----------------------------------------------------------------------
    def transfer(self,amount,destination):
        if self.check_funds(amount):
            self.withdraw(amount,f'Transfer to {destination.name}')
            destination.deposit(amount,f'Transfer from {self.name}')
            return True
        else:
            return False

    # -----------------------------------------------------------------------
    # Check whether the category has enough funds for a given amount
    # -----------------------------------------------------------------------
    def check_funds(self,amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    # -----------------------------------------------------------------------
    # Format the category ledger as a readable receipt when printed
    # -----------------------------------------------------------------------
    def __str__(self):
        title_line = self.name.center(30, "*")
        ledger_lines = []
        for entry in self.ledger:
            desc = f"{entry['description'][:23]:<23}"
            amt = f"{entry['amount']:>7.2f}"
            ledger_lines.append(f"{desc}{amt}")
        total_line = f"Total: {self.get_balance()}"
        return "\n".join([title_line, *ledger_lines, total_line])
                     
# ---------------------------------------------------------------------------
# Spend chart function: builds a vertical bar chart of spending percentages
# ---------------------------------------------------------------------------
def create_spend_chart(categories):
    lines = ["Percentage spent by category"]
    spents = []
    percentages = []

    # -----------------------------------------------------------------------
    # Step 1: Sum up total withdrawals (negative amounts) for each category
    # -----------------------------------------------------------------------
    for category in categories:
        spent = 0
        for entry in category.ledger:
            if entry["amount"] < 0:
                spent += abs(entry["amount"])
        spents.append(spent)

    # -----------------------------------------------------------------------
    # Step 2: Convert each category's spending to a percentage rounded down to 10
    # -----------------------------------------------------------------------
    total_spent = sum(spents)
    for s in spents:
        if total_spent > 0:
            perc = int((s / total_spent) * 100 // 10) * 10
        else:
            perc = 0
        percentages.append(perc)

    # -----------------------------------------------------------------------
    # Step 3: Build the y-axis (100 down to 0) and plot 'o' bars for each category
    # -----------------------------------------------------------------------
    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for perc in percentages:
            if perc >= level:
                row += "o  "
            else:
                row += "   "
        lines.append(row)

    # Add the horizontal divider line beneath the bars
    lines.append("    " + "-" * (3 * len(categories) + 1))

    # -----------------------------------------------------------------------
    # Step 4: Write category names vertically beneath the horizontal axis
    # -----------------------------------------------------------------------
    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        name_row = "     "
        for cat in categories:
            if i < len(cat.name):
                name_row += cat.name[i] + "  "
            else:
                name_row += "   "
        lines.append(name_row)

    return "\n".join(lines)