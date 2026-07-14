# DATA STRUCTURES LIBRARY
# Complete Project

stack = []
queue = []
numbers = []

while True:
    print("\n===== DATA STRUCTURES LIBRARY =====")
    print("1. Stack")
    print("2. Queue")
    print("3. Linear Search")
    print("4. Bubble Sort")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        while True:
            print("\n--- STACK ---")
            print("1. Push")
            print("2. Pop")
            print("3. Display")
            print("4. Back")

            ch = input("Enter Choice: ")

            if ch == "1":
                item = input("Enter Item: ")
                stack.append(item)
                print("Item Added")

            elif ch == "2":
                if stack:
                    print("Removed:", stack.pop())
                else:
                    print("Stack Empty")

            elif ch == "3":
                print("Stack:", stack)

            elif ch == "4":
                break

    elif choice == "2":
        while True:
            print("\n--- QUEUE ---")
            print("1. Enqueue")
            print("2. Dequeue")
            print("3. Display")
            print("4. Back")

            ch = input("Enter Choice: ")

            if ch == "1":
                item = input("Enter Item: ")
                queue.append(item)
                print("Item Added")

            elif ch == "2":
                if queue:
                    print("Removed:", queue.pop(0))
                else:
                    print("Queue Empty")

            elif ch == "3":
                print("Queue:", queue)

            elif ch == "4":
                break

    elif choice == "3":
        data = list(map(int, input("Enter Numbers: ").split()))
        key = int(input("Enter Number to Search: "))

        if key in data:
            print("Found at Position:", data.index(key) + 1)
        else:
            print("Not Found")

    elif choice == "4":
        data = list(map(int, input("Enter Numbers: ").split()))
        n = len(data)

        for i in range(n):
            for j in range(n - i - 1):
                if data[j] > data[j + 1]:
                    data[j], data[j + 1] = data[j + 1], data[j]

        print("Sorted List:", data)

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")