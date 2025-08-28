def modify_content(conten
t):
    # Example modification: convert text to uppercase
    return content.upper()

try:
    # Read from the original file
    with open("input.txt", "r") as infile:
        original_content = infile.read()

    # Modify the content
    modified_content = modify_content(original_content)

    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("File has been successfully modified and saved as 'output.txt'.")

except FileNotFoundError:
    print("Error: 'input.txt' not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
