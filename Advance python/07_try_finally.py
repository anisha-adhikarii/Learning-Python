def main():
    try:
        a = int(input("hey, Enter a number: "))
        print(a)

    except Exception as e:
        print(e)    

    finally: #finally block is always executed
        print("I am inside of finally block")

main()