phonebook = {
    "Sara": "9876543210",
    "david": " 9123456780",
    "surya":"9988776655"
}

name = input("enter a name to search:")
print("Number:", phonebook.get(name,"not found"))

delete_name = input("enter a name to delete:")

if delete_name in phonebook:
    del phonebook[delete_name]
    print(delete_name, "deleted successfully.")

else:
    print("cannot dlete. name not found.")

print("\nUpdated phonebook:", phonebook)
