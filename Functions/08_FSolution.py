def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")


print_kwargs(Name="Shaktiman", Power="Lazer")
print_kwargs(Name="Shaktiman")
print_kwargs(Name="Shaktiman", Power="Lazer", Enemy="Dr. Jackaal")