def greedy_daughters(X):
    original = X
    taken = []

    for i in range(3):
        eat = 1
        X -= 1

        if X % 3 != 0:
            print("Not possible for", original)
            return

        share = X // 3
        taken.append(eat + share)
        X -= share

    final_share = X // 3

    print("Initial Mangoes:", original)
    for i in range(3):
        print(f"Daughter {i+1} gets {taken[i] + final_share}")
greedy_daughters(25)
