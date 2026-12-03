# Dylan's Development Logs

### When Designing My Program

Initially, I had the idea of using a saved user account to verify an existing customer and their memebership. However, the assignment brief was requesting that the application should offer a quote for what the vehicle price would look like. After having realised I had overcomplicated my design, I returned to my flowchart in order to make my design simpler.

The program design in nature, still offers:
- incorporation of Input & Output
- Validation 
- Selection
- Repeatable loops
- Clear beginning and end, with a readable and understandable flow

These design qualities gave me the best foundation for my pseudo code, and implementation of my real program written in Python.

---
### When Coding My Program

When coding my program, I had the idea of creating a main function as the entry point to my application (found in main.py at the root of this repository). This opened the doors to thinking about how I could consider the seperation of concerns in regards to my program, by utilizing basic Object Oriented Programming principles. The OOP implementation in my program, is not best practice by OOP standard. However, through classing vehicles, users, and keeping helper functions/utilities in seperate files, I was able to create the seperation of concerns needed to keep my implementation as close to my initial program design as possible. 

Upon reflection, I did not need to use classes at all in order to build my program, and I could have built my entire program using utility/helper functions. However, I saw certain advantages to using classes, such as pre-generating data and keeping it saved in objects throughout the program to be used again when needed. And of course, it makes less mess!

---
### When Testing My Program

I ran several tests on my class objects, to ensure that they could behave as I intended them to. 

For example: 
- returning prices depending on the type of vehicle a certain object was. Implying that these objects could keep data persistent throughout the program - a feature I considered useful.
- successfully returning the type of the vehicle for when this data may be needed; such as determining whether or not a vehicle's type was high performance, which may provide discounted benefits towards the total if the customer has a gold membership.

These tests were implemented using a unit testing package known as pytest.

I encourage any reader to look at 'TESTING.md' in the repositories documentation folder, in order to discover my early implementations and failures.
