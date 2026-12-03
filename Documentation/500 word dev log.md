# Dylan's Development Logs

### When Designing My Program - TASK 1 (This line is not additional to my word count)

Initially, I had the idea of using a saved user account to verify an existing customer and their membership. However, the assignment brief was requesting that the application should offer a quote for what the vehicle price would look like. After having realised I had overcomplicated my design, I returned to my flowchart in order to make my design simpler.

The program design in nature, still offers:
- incorporation of Input & Output
- Validation 
- Selection
- Repeatable loops
- Clear beginning and end, with a readable and understandable flow

---
### When Coding My Program - TASK 2 (This line is not additional to my word count)

When coding my program, I had the idea of creating a main function as the entry point to my application (found in main.py at the root of this repository). This opened the doors to thinking about how I could consider the separation of concerns in regards to my program, by utilizing basic Object Oriented Programming principles. The OOP implementation in my program, is not best practice by OOP standard. However, through classing vehicles, users, and keeping helper functions/utilities in separate files, I was able to create the separation of concerns needed to keep my implementation as close to my initial program design as possible. 

---
### When Testing My Program - TASK 3 (This line is not additional to my word count)

I ran several tests on my class objects, to ensure that they could behave as I intended them to. 

For example: 
- returning prices depending on the type of vehicle a certain object was. Implying that these objects could keep data persistent throughout the program - a feature I considered useful.
- successfully returning the type of the vehicle for when this data may be needed; such as determining whether or not a vehicle's type was high performance, which may provide discounted benefits towards the total if the customer has a gold membership.

I encourage any reader to look at 'TESTING.md' in the repository's documentation folder, in order to discover my early implementations and failures.

In addition to my unit testing documentation, I can run the program in my terminal and I can successfully reach the end of the program receiving a quote that can be different depending on the data I input.

- Here you can see the validation of input is not correct, and therefore repeats the question in order to obtain a valid input
![alt text](image.png)

- Here you can see that I have designed my program to detect anything that is not a number, and inform the user to enter a number. The question repeats
![alt text](image-1.png)

- If I do not select either YES or NO, the program assumes the user does not want insurance, which may not be good software design
![alt text](image-2.png)

- The way I fixed this problem, was to detect if the answer was not yes or no, then repeat the question if the input was not a valid input.
- When changing the validation logic in this code, I receved this error:

![alt text](image-3.png)

It basically just means that nothing was indented into the while loop, since a while loop expects an indented block.

- The Fixed Insurance choice validation in my program
- As you can see, this is a much better flow for the user in case they made a mistake
![alt text](image-4.png)


