
from shapes import Rectangle, Square, Circle, Triangle


def get_positive_integer(message):
    while True:
        try:
            number = int(input(message))

            if number > 0:
                return number

            print("Please enter a positive integer.")

        except ValueError:
            print("Invalid input! Please enter a positive integer.")


def main():

    while True:

        print("\n")
        print("================================")
        print("       GEOMETRIC SHAPES")
        print("================================")
        print("1. Rectangle")
        print("2. Square")
        print("3. Circle")
        print("4. Triangle")
        print("5. Exit")
        print("================================")

        choice = input("Select an option: ")

        try:

            if choice == "1":

                width = get_positive_integer("Enter width: ")
                height = get_positive_integer("Enter height: ")

                shape = Rectangle(width, height)

            elif choice == "2":

                side = get_positive_integer("Enter side length: ")

                shape = Square(side)

            elif choice == "3":

                radius = get_positive_integer("Enter radius: ")

                shape = Circle(radius)

            elif choice == "4":

                side_a = get_positive_integer("Enter side A: ")
                side_b = get_positive_integer("Enter side B: ")
                side_c = get_positive_integer("Enter side C: ")

                shape = Triangle(side_a, side_b, side_c)

            elif choice == "5":

                print("Program terminated successfully.")
                break

            else:

                print("Invalid option! Please try again.")
                continue

            shape.display()

        except ValueError as error:

            print(f"Error: {error}")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
