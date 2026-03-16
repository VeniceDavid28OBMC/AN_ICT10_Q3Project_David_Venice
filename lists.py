from pyscript import document

def show_players(event):
    players = [
        "Ayson, K.",
        "Basilio, B.",
        "Basilio, S",
        "Becker, Y.",
        "Buñag, E.",
        "Castro, S.",
        "Capati, M",
        "Chua, J.",
        "Crisostomo, A.",
        "David, V.",
        "Dizon, S.",
        "Dumandan, M.",
        "Ferrer, S.",
        "Galang, G.",
        "Garcia, A.",
        "Gorospe, K.",
        "Joson, M.",
        "Marcelo, C.",
        "Manaloto, Z.",
        "Muyrong, A.",
        "Pangilinan, Z",
        "Panlaqui, M",
        "Pare, T.",
        "Ponio, M.",
        "Sunga, Q.",
        "Sze, D.",
        "Wijangco, P.",
        "Yabut, T."
    ]
    
    ul = document.getElementById("players-list")
    ul.innerHTML = ""  
    
    for i, person in enumerate(players, start=1):
        li = document.createElement("li")
        li.innerText = f"{i}) {person}"
        ul.appendChild(li)