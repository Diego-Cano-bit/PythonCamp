# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

'''In this lab, you will build a User Configuration Manager that allows users to manage their settings such as theme, language, and notifications. 
You will implement functions to add, update, delete, and view user settings.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should define a function named add_setting with two parameters representing a dictionary of settings and a tuple containing a key-value pair.

The add_setting function should:

Convert the key and value to lowercase.
If the key exists, return Setting '[key]' already exists! Cannot add a new setting with this name.
If the key doesn't exist, add the key-value pair to the given dictionary of settings and return Setting '[key]' added with value '[value]' successfully!
The messages returned should have the key and value in lowercase.
You should define a function named update_setting with two parameters representing a dictionary of settings and a tuple containing a key-value pair.

The update_setting function should:

Convert the key and value to lowercase.
If the key exists, update its value in the given dictionary of settings and return Setting '[key]' updated to '[value]' successfully!
If the key doesn't exist, return Setting '[key]' does not exist! Cannot update a non-existing setting.
The messages returned should have the key and value in lowercase.
You should define a function named delete_setting with two parameters representing a dictionary of settings and a key.

The delete_setting function should:

Convert the key passed to lowercase.
If the key exists, remove the key-value pair from the given dictionary of settings and return Setting '[key]' deleted successfully!
If the key does not exist, return Setting not found!
The messages returned should have the key in lowercase.
You should define a function named view_settings with one parameter representing a dictionary of settings.

The view_settings function should:

Return No settings available. if the given dictionary of settings is empty.
If the dictionary contains any settings, return a string displaying the settings. The string should start with Current User Settings: 
followed by the key-value pairs, each on a new line and with the key capitalized, and the string should end with a newline character 
after the last setting. For example, view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}) should return:
Current User Settings:
Theme: dark
Notifications: enabled
Volume: high

For testing the code, you should create a dictionary named test_settings to store some user configuration preferences.

Tests:
Task:1. You should create a dictionary named test_settings and add some values to it.
Task:2. You should define a function named add_setting.
Task:3. The add_setting function should have two parameters.
Task:4. add_setting should convert the key to lowercase.
Task:5. add_setting should convert the value to lowercase.
Task:6. add_setting({'theme': 'light', 'language': 'English'}, ('THEME', 'dark')) should return the error message Setting 'theme' 
already exists! Cannot add a new setting with this name.
Task:7. add_setting({'theme': 'light'}, ('volume', 'high')) should add a new key-value pair and return the success message Setting 'volume' 
added with value 'high' successfully!
Task:8. add_setting should correctly add the given key-value pair to the dictionary.
Task:9. You should define a function named update_setting.
Task:10. The update_setting function should have two parameters.
Task:11. The update_setting function should convert the key to lowercase.
Task:12. The update_setting function should convert the value to lowercase.
Task:13. update_setting({'theme': 'light', 'language': 'English'}, ('theme', 'dark')) should update an existing key and return the success 
message Setting 'theme' updated to 'dark' successfully!
Task:14. update_setting({'theme': 'light'}, ('volume', 'high')) should return the error message Setting 'volume' does not exist! Cannot 
update a non-existing setting. when the key doesn't exist.
Task:15. update_setting should correctly update the given key-value pair in the dictionary.
Task:16. You should define a function named delete_setting.
Task:17. The delete_setting function should have two parameters.
Task:18. delete_setting should convert the key to lowercase.
Task:19. delete_setting({'theme': 'light', 'language': 'English'}, 'theme') should remove the existing key and return the success 
message Setting 'theme' deleted successfully!
Task:20. delete_setting should return the error message Setting not found! when the key doesn't exist.
Task:21. delete_setting should correctly remove the given key from the dictionary.
Task:22. You should define a function named view_settings.
Task:23. The view_settings function should have one parameter.
Task:24. view_settings should return the message No settings available. if the given dictionary is empty.
Task:25. view_settings should return formatted settings for a non-empty dictionary.
Task:26. view_settings should capitalize the first letter of each setting name.
Task:27. view_settings should display the correct results and end with a newline character.'''

# ---------------------------------------------------------------------------
# Sample data: dictionary storing initial user configuration preferences
# ---------------------------------------------------------------------------
test_settings = {
    'theme': 'Dark',
    'language': 'English',
    'notifications': 'On'
}

# ---------------------------------------------------------------------------
# Display each key-value pair in the sample settings dictionary
# ---------------------------------------------------------------------------
for options in test_settings.items():
    print(options)

# ---------------------------------------------------------------------------
# Function: add_setting
# Adds a new (key, value) pair in lowercase to the settings dictionary if
# the key does not already exist, and returns a status message.
# ---------------------------------------------------------------------------
def add_setting(setting, options):
    (key, value) = options
    key = key.lower()
    value = value.lower()
    if key in setting:
        return(f'''Setting '{key}' already exists! Cannot add a new setting with this name.''')
    else: 
        setting[key] = value
        return (f'''Setting '{key}' added with value '{value}' successfully!''')

# ---------------------------------------------------------------------------
# Function: update_setting
# Updates an existing key's value (both converted to lowercase) in the
# settings dictionary, or returns an error message if the key is missing.
# ---------------------------------------------------------------------------
def update_setting(setting, options):
    (key, value) = options
    key = key.lower()
    value = value.lower()
    if key in setting:
        setting[key] = value
        return(f'''Setting '{key}' updated to '{value}' successfully!''')
    else:
        return(f'''Setting '{key}' does not exist! Cannot update a non-existing setting.''')

# ---------------------------------------------------------------------------
# Function: delete_setting
# Removes a setting by its lowercase key if it exists in the dictionary,
# otherwise returns a not-found message.
# ---------------------------------------------------------------------------
def delete_setting(setting, key):
    key = key.lower()
    if key in setting:
        setting.pop(key)
        return(f'''Setting '{key}' deleted successfully!''')
    else:
        return(f'Setting not found!')

# ---------------------------------------------------------------------------
# Function: view_settings
# Formats all current settings into a multi-line string with capitalized
# keys, or returns a fallback message when the dictionary is empty.
# ---------------------------------------------------------------------------
def view_settings(setting):
    if not setting:
        return('No settings available.')
    else:
        visual = (f"Current User Settings:\n" )
        for key, value in setting.items():
            visual += f"{key.capitalize()}: {value}\n"
    return visual