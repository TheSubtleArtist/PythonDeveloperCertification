def welcome_bot():
    # Step 1: Create a list of size 6
    # Step 2: Store each word of the message "Hello world, I am learning Python!" into the list
    # Step 3: Print only the first 3 words ("Hello" , "world," , "I")
    # Step 4: Reassign the list to a new size of 10 (filled with None)
    # Step 5: Try printing words[0] again and observe what happens
    string = "Hello world, I am learning Python!"
    botList = string.split()
    print('\n'.join(botList[:3]))
    botList.clear()
    botList = [None] * 10
    print(botList[0])
    pass

welcome_bot()