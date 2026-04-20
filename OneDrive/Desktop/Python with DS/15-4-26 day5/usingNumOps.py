import sys
import numOps

if __name__ == "__main__":
    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])

        print("Addition:", numOps.add(a, b))
        print("Subtraction:", numOps.sub(a, b))
        print("Multiplication:", numOps.mul(a, b))

    except IndexError:
        print("Please provide 2 arguments")

    except ValueError:
        print("Enter valid integers only")
    #python usingNumOps.py 100 102(add this in powershell)