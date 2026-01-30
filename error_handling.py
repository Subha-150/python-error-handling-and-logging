# error_handling.py

import logging

# 5 & 6. Configure logging and save logs to a file
logging.basicConfig(
    filename="error_log.txt",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def simulate_errors(choice):
    try:
        # 8. Simulate runtime errors
        if choice == 1:
            x = int("abc")              # ValueError
        elif choice == 2:
            a = 10 / 0                  # ZeroDivisionError
        elif choice == 3:
            lst = [1, 2, 3]
            print(lst[5])               # IndexError
        else:
            print("No error occurred")

    # 3. Handle multiple exceptions
    except ValueError as ve:
        logging.error("ValueError occurred: %s", ve)
        print("Custom Error: Invalid value provided.")

    except ZeroDivisionError as zde:
        logging.error("ZeroDivisionError occurred: %s", zde)
        print("Custom Error: Division by zero is not allowed.")

    except IndexError as ie:
        logging.error("IndexError occurred: %s", ie)
        print("Custom Error: List index out of range.")

    # 4. else block
    else:
        print("Program executed successfully without errors.")

    # 4. finally block
    finally:
        print("Execution completed.\n")


# Main execution
if __name__ == "__main__":
    print("Choose an error to simulate:")
    print("1 - ValueError")
    print("2 - ZeroDivisionError")
    print("3 - IndexError")
    print("Any other number - No error")

    user_choice = int(input("Enter your choice: "))
    simulate_errors(user_choice)
