from js import document

def display_info(event=None): # to display information once button is clicked
    name = document.getElementById("name").value.strip()
    age = document.getElementById("age").value.strip()
    school = document.getElementById("school").value.strip()
    if not name or not age or not school:
        message = "Please complete all fields before generating the message." # Validation for empty fields
    else:
        message = f"""{name} is {age} years old and studies at {school}. This message was generated through input fields and displayed using a multiline string in Python via Pyscript."""
    document.getElementById("output").innerText = message

def clear_content(event=None): # to clear the information once button is clicked
    fields = ["name", "age", "school"]
    for field in fields:
        document.getElementById(field).value = ""
    document.getElementById("output").innerText = ""