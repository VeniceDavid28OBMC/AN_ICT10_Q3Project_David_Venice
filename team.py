from pyscript import document

def function(event):
    registration = document.getElementById("registration").checked
    clearance = document.getElementById("clearance").checked
    grade = document.getElementById("grade").value
    section = document.getElementById("section").value
    result = document.getElementById("result")
    logo = document.getElementById("team-logo")

    logo.style.display = "none"
    logo.src = ""

    if not registration and not clearance:
        result.innerHTML = "Missing registration and clearance"
        result.style.color = "#1f2a44"
        return
    elif not registration:
        result.innerHTML = "Missing registration"
        result.style.color = "#1f2a44"
        return
    elif not clearance:
        result.innerHTML = "Missing clearance"
        result.style.color = "#1f2a44"
        return

    team = ""
    color = "#1f2a44"
    img_src = ""

    if grade == "7" and section == "Emerald":
        team = "Congratulations! You are part of Green Hornets!"
        color = "green"
        img_src = "green_hornets.png"

    elif grade == "7" and section == "Ruby":
        team = "Congratulations! You are part of Yellow Tigers!"
        color = "gold"
        img_src = "yellow_tigers.jpg"

    elif grade == "8" and section == "Ruby":
        team = "Congratulations! You are part of Blue Bears!"
        color = "royalblue"
        img_src = "blue_bears.jpg"

    elif grade == "8" and section == "Emerald":
        team = "Congratulations! You are part of Red Bulldogs!"
        color = "crimson"
        img_src = "red_bulldogs.jpg"

    elif grade == "9" and section == "Ruby":
        team = "Congratulations! You are part of Blue Bears!"
        color = "royalblue"
        img_src = "blue_bears.jpg"

    elif grade == "9" and section == "Emerald":
        team = "Congratulations! You are part of Red Bulldogs!"
        color = "crimson"
        img_src = "red_bulldogs.jpg"

    elif grade == "10" and section == "Emerald":
        team = "Congratulations! You are part of Green Hornets!"
        color = "green"
        img_src = "green_hornets.png"

    elif grade == "10" and section == "Ruby":
        team = "Congratulations! You are part of Yellow Tigers!"
        color = "gold"
        img_src = "yellow_tigers.jpg"

    elif grade == "11" and section == "Luna":
        team = "Congratulations! You are part of Blue Bears!"
        color = "royalblue"
        img_src = "blue_bears.jpg"

    elif grade == "11" and section == "Amorsolo":
        team = "Congratulations! You are part of Red Bulldogs!"
        color = "crimson"
        img_src = "red_bulldogs.jpg"

    elif grade == "12" and section == "Jose":
        team = "Congratulations! You are part of Green Hornets!"
        color = "green"
        img_src = "green_hornets.png"

    elif grade == "12" and section == "Tinio":
        team = "Congratulations! You are part of Yellow Tigers!"
        color = "gold"
        img_src = "yellow_tigers.jpg"

    else:
        team = "Team not assigned"
        color = "#1f2a44"
        img_src = ""

    result.innerHTML = team
    result.style.color = color

    if img_src:
        logo.src = img_src
        logo.style.display = "block"
    else:
        logo.style.display = "none"