import sys
import bitOps

if __name__ == "__main__":
    try:
        a = int(sys.argv[1])
        b = int(sys.argv[2])
        c = int(sys.argv[3])

        print("AND:", bitOps.bit_and(a, b))
        print("OR:", bitOps.bit_or(a, b))
        print("XOR:", bitOps.bit_xor(b, c))

    except IndexError:
        print("Please provide 3 command line arguments")

    except ValueError:
        print("Invalid input! Please enter integers only")
  #cd "day5"  #python usingBitOps.py 10 2 3 (typing this on powershell)