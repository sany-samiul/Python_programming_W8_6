
from svgwrite import Drawing
import drawLib


def main() -> None:
    print("Program starting.")

    Dwg = Drawing()
    Running = True

    while Running:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")

        Choice = input("Your choice: ")

        if Choice == "1":
            print("Insert square")
            Left = float(input("- Left edge position: "))
            Top = float(input("- Top edge position: "))
            SideLength = float(input("- Side length: "))
            Color = input("- Fill color: ")
            StrokeColor = input("- Stroke color: ")

            drawLib.drawSquare(
                Dwg, Left, Top, SideLength, Color, StrokeColor
            )

        elif Choice == "2":
            print("Insert circle")
            CenterX = float(input("- Center X coord: "))
            CenterY = float(input("- Center Y coord: "))
            Radius = float(input("- Radius: "))
            Color = input("- Fill color: ")
            StrokeColor = input("- Stroke color: ")

            drawLib.drawCircle(
                Dwg, CenterX, CenterY, Radius, Color, StrokeColor
            )

        elif Choice == "3":
            Filename = input("Insert filename: ")
            print(f'Saving file to "{Filename}"')
            Proceed = input("Proceed (y/n)?: ")

            if Proceed.lower() == "y":
                drawLib.saveSvg(Dwg, Filename)
                print("Vector saved successfully!")

        elif Choice == "0":
            Running = False
            print("Exiting program.")

        else:
            print("Invalid choice.")

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()

