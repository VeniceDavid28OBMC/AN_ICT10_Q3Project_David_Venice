from pyscript import document

def sign_in(event=None):
    password = document.getElementById("password").value
    result = document.getElementById("result")
    
    if not any(c.isalpha() for c in password):
        result.innerHTML = "Password must have at least one letter."
    elif not any(c.isdigit() for c in password):
        result.innerHTML = "Password must have at least one number."
    elif len(password) < 10:
        result.innerHTML = "Password must be at least 10 characters long."
    else:
        result.innerHTML = "Password is valid!"
