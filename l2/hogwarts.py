students = [
    {
        "name": "Hermione",
        "house": "Gryffindor",
        "patronus": "otter"
    },
    {
        "name": "Harry",
        "house": "Gryffindor",
        "patronus": "stag"
    },
    {
        "name": "Ron",
        "house": "Gryffindor",
        "patronus": "terrier"
    },
    {
        "name": "Draco",
        "house": "Slytherin",
        "patronus": None
    }
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
