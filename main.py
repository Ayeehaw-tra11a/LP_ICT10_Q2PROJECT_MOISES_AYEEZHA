# main.py
from pyscript import document, display


def candidate_checker(e):
    club_members = [
        "Snark Sahur",
        "Ayeezha Moises",
        "Seren Clay",
        "Tung Tung Sahur",
    ]
    f_name = document.getElementById("first_name").value
    l_name = document.getElementById("last_name").value
    candidate = f"{f_name.strip()} {l_name.strip()}"
    member_checker = candidate.lower() in {
        member.lower() for member in club_members
    }
    messages = (
        f"Sorry {candidate}, your name is not on the list.",
        f"Congratulations {candidate}! You are now part of the CATTT^3 club.",
    )
    document.getElementById("result").innerHTML = messages[member_checker]


def result_checker(e):
    document.getElementById("output").innerHTML = " "
    grade7 = {"Alice Blue", "Anita Bath", "Justin Case"}
    grade8 = {"Eileen Dover", "Ella Vator", "Joe Kerr", "Paige Turner"}
    grade9 = {"Sheldon Cooper", "Billy Sparks", "Tam Nguyen"}
    grade10 = {
        "Juanito Lakarin",
        "Restituto Fruto",
        "Ligaya Anonuevo",
        "Francisco Portero",
    }
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value
    new_members = f"{first_name.strip()} {last_name.strip()}".strip()
    new_members_set = {new_members} if new_members else set()
    all_members = grade7 | grade8 | grade9 | grade10 | new_members_set
    total_members = len(all_members)
    members_list = "<br>".join(sorted(all_members))
    document.getElementById("output").innerHTML = f"All members:<br> {members_list}"
    display(f"Total members: {total_members}", target="output")


# Skills test - 2nd Quarter
non_metals = {
    "Cl": ("Chlorine", "17", "35.45"),
    "Si": ("Silicon", "14", "28.085"),
    "Ge": ("Germanium", "32", "72.630"),
    "Ne": ("Neon", "10", "20.180"),
    "Ar": ("Argon", "18", "39.948"),
}


def element_checker(e):
    document.getElementById("result").innerHTML = " "
    element1 = document.getElementById("element_name").value.strip()

    result = non_metals.get(
        element1,
        ("Element not found", "-", "-"),
    )
    document.getElementById("result").innerHTML = f"""
<b>Symbol:</b> {element1}<br>
<b>Element:</b> {result[0]}<br>
<b>Atomic Number:</b> {result[1]}<br>
<b>Atomic Mass:</b> {result[2]}
"""
