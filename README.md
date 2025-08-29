# OOP Assignment

This project contains my solutions for two OOP activities in Python:

1. Assignment 1 – Design Your Own Class**
2. Activity 2 – Polymorphism Challenge**

It shows how classes, objects, inheritance, and polymorphism work in a fun and easy way.

## Assignment 1: Design Your Own Class

I created a Smartphone class with attributes and methods, and then extended it with a Smartwatch class.

* Smartphone can:

  * store brand and model
  * make a call (`call()`)
  * show info (`info()`)

* Smartwatch:

  * inherits from Smartphone
  * has an extra attribute (`strap_color`)
  * overrides the `info()` method to show something different

### Example Output

This is a Samsung smartphone, model Galaxy A12.
Samsung Galaxy A12 is making a call...
This is an Apple smartwatch with black strap.

## Activity 2: Polymorphism Challenge

I created an **Animal** class and then made three animals (`Dog`, `Bird`, `Fish`) that each move in a different way.

Even though they all use the same method name `move()`, they give different results depending on the animal.

* Dog → `Dog is running `
* Bird → `Bird is flying `
* Fish → `Fish is swimming`

### Example Output

Dog is running
Bird is flying
Fish is swimming

How to Run

1. Save the file as `assignment.py` (or use the provided one).
2. Run it in your terminal with:

  What I Learned

* How to **create a class** with attributes and methods
* How to use **constructors (`__init__`)** to give each object unique values
* How **inheritance** works (Smartwatch inherits from Smartphone)
* How **polymorphism** works (same method name, different behavior in subclasses)

  This project helped me understand the basics of OOP in a simple and practical way.





Would you like me to also add **a simple diagram (ASCII style)** in the README to show how `Smartphone → Smartwatch` and `Animal → Dog/Bird/Fish` are connected?
