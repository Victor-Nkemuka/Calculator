# Calculator V 3.11 (2025 Model)

A menu-driven **Python calculator** that performs a wide range of **mathematical, algebraic, and geometric computations**. This project is intended for learning, practice, and general-purpose calculations via the command line.

---

## Features

### Basic Arithmetic
- Addition (multiple numbers)
- Subtraction (multiple numbers)
- Multiplication (multiple numbers)
- Division with rounding and error handling

### Geometry (2D Shapes)
- Area of:
  - Triangle
  - Square
  - Rhombus
  - Trapezium
  - Rectangle
  - Parallelogram
  - Circle  
- Supports multiple formulas depending on available inputs

### Geometry (3D Shapes)
- Area of:
  - Cube
  - Sphere
  - Cone
  - Cylinder
- Volume of:
  - Cube
  - Sphere

### Algebra
- Quadratic equations:
  - Using quadratic formula
  - Completing the square
- Factorials
- Permutations and Combinations (nPr, nCr)
- Binomial expansion using coefficients

### Perimeters
- Triangle
- Square
- Rectangle
- Rhombus
- Trapezium
- Parallelogram
- Circle
- Cube
- Cuboid
- Cone
- Cylinder
- Sphere (circumference-based)

### Interface
- ASCII banner display using the `art` library

---

## Requirements

- Python **3.8+**
- Libraries:
  - `math` (built-in)
  - `art`

Install the external dependency:
```bash
pip install art
```
### How to Run

1. Clone the repository:
```
git clone https://github.com/Victor-Nkemuka/calculator-v3.11.git
```

2. Navigate into the project directory:
```
cd calculator-v3.11
```

3. Run the program:
```
python calculator.py
```
4. Follow the on-screen menu to select the desired operation.

### Usage Notes

Enter `0` for values that are not available; the program selects the appropriate formula.

Trigonometric functions expect angles in radians.

Division includes basic handling for division-by-zero errors.

Inputs are generally expected to be integers unless stated otherwise.

### Project Structure
```
calculator-v3.11/
│
├── calculator.py
└── README.md
```
### Purpose

This project is suitable for:

- Python learners

- Mathematics practice

- Demonstrating function-based programming

- Console application development

### Future Improvements

1. Add a graphical user interface (GUI)
2. Improve input validation
3. Support degrees for trigonometry
4. Refactor into object-oriented design
5. Add automated tests

### License

This project is intended for educational and personal use.

### Author

Victor Ebere
