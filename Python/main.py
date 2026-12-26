print("Learning Python For Ai Engineering")

number_one = 10
number_two = 20

learner = True
learned = False
defination = None

if learner or not learned:
    defination = "Still learning Python for AI Engineering"

if learner and not learned:
    defination = "Learning Python for AI Engineering"


print(f"Learner: {learner}, Learned: {learned}, Defination: {defination}")

my_arrary = [1, 2, 3, 4, 5]

my_arrary.append(6)

arrary_length = len(my_arrary)

if 6 in my_arrary:
    print("6 is present in the array")


print(f"Length of the array: {arrary_length}")

notes = [
    {
        "id": 1,
        "title": "first note",
        "content": "This is the content of the first note.",
        "author": "John Doe",
        "Status": "Active",
        'learner': True
    },
    {
        "id": 2,
        "title": "second note",
        "content": "This is the content of the second note.",
        "author": "Jane Smith",
        "Status": "Active",
        "learner": False
    },
    {
        "id": 3,
        "title": "third note",
        "content": "This is the content of the third note.",
        "author": "Alice Johnson",
        "Status": "Inactive",
        "learner": True
    }
]

def arrary_result(arr):
    for arr in my_arrary:
        print(arr)



def notes_result(notes: list):

    for note in notes:
        if note['id'] == 2:
            continue
        else:
            print(
                f"Note ID: {note['id']}, "
                f"Title: {note['title']}, "
                f"Author: {note['author']}, "
                f"Content: {note['content']}, "
                f"Status: {note['Status']}, "
                f"Learner: {note['learner']}"
            )

query_title = "First Note"

for note in notes:
    if  query_title.lower() in note['title'] :
        print(f"Found Note: {note['title']} by {note['author']}")
        notes_result([note])

# // add a function to query notes based on status
def query_notes(notes: list, status: str):
    filtered_notes = [note for note in notes if note['Status'] == status]
    return filtered_notes

query_result = query_notes(notes, "Active") 
notes_result(query_result)

arrary_result(my_arrary)
# notes_result(notes)

def sum_numbers(a: int, b: int) -> int:
    return a + b

def multiply_numbers(a: int, b: int) -> int:
    return a * b

def divide_numbers(a: float, b: float) -> float:
    if b != 0:
        return a / b
    else:
        return "Cannot divide by zero"

result = sum_numbers(number_one, number_two)
print(f"The sum of {number_one} and {number_two} is {result}")

result = multiply_numbers(number_one, number_two)
print(f"The product of {number_one} and {number_two} is {result}")

result = divide_numbers(number_one, number_two)
print(f"The quotient of {number_one} and {number_two} is {result}")