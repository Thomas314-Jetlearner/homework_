while True:
  filename = input("Enter the name of the file to read or type quit to exit: ")

  if filename.lower() == "quit":
    print("Goodbye!")
    break

  try:
    with open(filename, "r") as file:
      content = file.read()
      print(content)
      break

  except FileNotFoundError:
    print("That file does not exist.")
    try_again = input("Would you like to try again? (yes or no): ")
    if try_again.lower() != "yes":
      print("Thank you for using my program.")
      break