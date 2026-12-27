num1 = 20
num2 = 6

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Power:", num1 ** 2)

a = 20
b = 10

print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

age = 24
has_certificate = True

result = age >= 18 and has_certificate

print(result)

age = 24
knows_python = True
has_project = True

eligible = (
    age >= 18
    and knows_python
    and has_project
)

print("Eligible:", eligible)

skills = ["PHP", "Laravel", "Python", "React"]

print("Python" in skills)
print("Java" in skills)
print("Java" not in skills)


available_categories = [
    "Laptop",
    "Mobile",
    "Tablet",
    "Desktop"
]

category = "Laptop"

if category in available_categories:
    print("Category Available")
else:
    print("Category Not Available")



age = 24
has_nid = True

if age >= 18:
    if has_nid:
        print("Registration Approved")
    else:
        print("NID Required")
else:
    print("Age Requirement Not Met")



# if ($user->is_active) {
#     if ($user->hasPermissionTo('create')) {
#         echo "Access Granted";
#     }
# }

# user = {
#     "is_active": True,
#     "has_permission": True
# }

# if user_is_active:
#     if has_permission:
#         print("Access Granted")