# **kwargs concept in functions:


def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


print_kwargs(name="shivam", branch="CSE")
print_kwargs(name="shivam", branch="CSE", session="2023-2026")
print_kwargs(branch="CSE", name="shivam", college="BBDNIIT")
print_kwargs(name="shivam", location="LKO", status="Fresher", passout="2026")