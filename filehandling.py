def main():
    while True:
        filename = input("Enter the filename to read (or 'quit' to exit): ").strip()
        if filename.lower() == 'quit':
            print("Exiting program. Goodbye!")
            return
        
        try:
            with open(filename, 'r') as file:
                content = file.read()
        except FileNotFoundError:
            print(f"Error: The file '{filename}' does not exist. Please try again.")
            continue
        except PermissionError:
            print(f"Error: Permission denied to read '{filename}'. Please try another file.")
            continue
        except Exception as e:
            print(f"An unexpected error occurred: {e}. Please try again.")
            continue
        else:
            # Modify the content (example: convert to uppercase)
            modified_content = content.upper()
            
            # Generate new filename
            if '.' in filename:
                name, ext = filename.rsplit('.', 1)
                new_filename = f"{name}_modified.{ext}"
            else:
                new_filename = f"{filename}_modified"
            
            # Write modified content to new file
            try:
                with open(new_filename, 'w') as new_file:
                    new_file.write(modified_content)
            except Exception as e:
                print(f"Error writing to file '{new_filename}': {e}")
            else:
                print(f"Modified content successfully written to '{new_filename}'!")
            break

if __name__ == "__main__":
    main()