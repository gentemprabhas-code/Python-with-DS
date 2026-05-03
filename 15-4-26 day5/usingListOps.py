import sys
import ListOps

if __name__ == "__main__":
    try:
        n = int(sys.argv[1])      # 1D list size
        rows = int(sys.argv[2])   # rows
        cols = int(sys.argv[3])   # cols
        start = int(sys.argv[4])  # starting number

        print("1D List:", ListOps.create_1d(n))

        matrix = ListOps.create_matrix(rows, cols, start)
        print("Matrix:")
        for row in matrix:
            print(row)

    except IndexError:
        print("Provide 4 arguments: n rows cols start")

    except ValueError:
        print("Enter valid integers only")
#python usingListOps.py 10 3 4 1