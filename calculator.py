!pip install art
import art
import math

def my_capacity():
  print(art.text2art('calculator V 3.11 2025  Model',font = 'tarty1'))
  tasks=('1.Areas of 2d-shapes', '2.Addition', '3.Substraction', '4.Multiplication' ,'5.division', '6.Quadratic Equations' , '7.Factorial','8.Area of cube', '9.Area of sphere', '10. Area of Cone', '11.Area of cylinder', '12.Perimeters','13.Permutations and combinations', '14.Binomial_expansion')
  return tasks

def your_work():
  global work
  work = int(input('What do you want to work on?: '))
  return work
print(my_capacity())
your_work()

def area_2d():
  shape= ['1.Triangle', '2.Square','3.Rhombus','4.Trapezium', '5.Rectangle','6.Parallelogram', '7.Circle','8.Segment' ]
  print(shape)
  which_shape= int(input('Which shape do you want to work on?: '))
  area = 0 # Initialize area
  if which_shape==1:
    print('Enter Zero if they don\'t have a value')
    l1= int(input('Enter the length the slant line on the left: '))
    l2=int(input('Enter the length of the second slant line:'))
    b= int(input('Enter the base: '))
    h= int(input('Enter the height... vertical line that divides the trinagle into two equal half : '))
    i= int(input('Enter the angle in between the two lines given: '))

    if l1==0 and i == 0 and l2==0:
      area = 0.5*b*h
    elif i==0 and h==0:
      s= (l1 + b+ l2)/2
      area= math.sqrt(s*(s-l1)*(s-l2)*(s-b))
    elif h==0 and l1==0:
      area= 0.5*l2*b*math.sin(i)
    elif h==0 and l2==0:
      area= 0.5*l1*b*math.sin(i)
  elif which_shape==2:
    print('Enter Zero if they don\'t have a value')
    l= int(input('Enter the length: '))
    d= int(input('Enter the diagonal: '))
    if d==0:
      area = l**2
    elif l==0:
      area= (d**2)/2
  elif which_shape==3:
    print('Enter Zero if they don\'t have a value')
    d1= int(input('Enter the length of the first diagonal: '))
    d2= int(input('Enter the length of the second diagonal: '))
    b= int(input('Enter the base: '))
    h= int(input('Enter the Height:'))
    if d1==0 and d2==0:
      area= b * h
    elif b==0 and h==0:
      area= (d1*d2)/2
  elif which_shape==4:
    print('Enter Zero if they don\'t have a value')
    a= int(input('Enter the length of the short Horizontal Line:'))
    b= int(input('Enter the length of the long hoizontal line'))
    h= int(input('Enter the length of the vertical line joining a and b together:'))

    area= 0.5*(a+b)*h
  elif which_shape==5:
    print('Enter Zero if they don\'t have a value')
    l= int(input('Enter the length: '))
    b= int(input('Enter the breadth: '))
    area= l*b

  elif which_shape==6:
    print('Enter Zero if they don\'t have a value')
    b= int(input('Enter the breadth: '))
    h= int(input('Enter the height: '))
    i= int(input('Enter the angle between the lines'))
    if i== 0:
      area= b * h
    elif h== 0:
      a=int(input('Enter the length of the 1st line holding the angle: '))
      b=int(input('Enter the length of the 2nd line holding the angle: '))
      area= 0.5*a*b*math.sin(i)
  elif which_shape==7:
    print('Enter Zero if they don\'t have a value')
    r= int(input('Enter the radius: '))
    d= int(input('Enter the diameter: '))
    c= int(input('Enter the circumference: '))
    if d==0 and c==0:
      area= math.pi*r**2
    elif r==0 and c==0:
      area= (d**2)/4
    elif r==0 and d==0:
      area= c**2/(4*math.pi)
  return area

def addition():
  num_str = input('Enter the numbers you want to add, separated by commas: ')
  num_list = [int(x) for x in num_str.split(',')]
  add = sum(num_list)
  return add

def substraction():
  num= int(input('Enter the number of numbers you want to subtract: '))
  first= int(input('Enter the first number: '))
  second= int(input('Enter the second number: '))
  total= first - second
  for i in range(2,num):
    remianing= int(input('Enter the next number: '))
    total= total - remianing
  return total

def multiplication():
  num= int(input('Enter the number of numbers you want to multiply: '))
  first= int(input('Enter the first number: '))
  second= int(input('Enter the second number: '))
  multiplied = first * second
  for i in range(2,num):
    remianing= int(input('Enter the next number: '))
    multiplied= multiplied* remianing
  return multiplied

def division():
  try:
    num= int(input('Enter the number of numbers you want to divide: '))
    first= int(input('Enter the first number: '))
    second= int(input('Enter the second number: '))
    divided = first / second
    for i in range(2,num):
      remianing= int(input('Enter the next number: '))
      divided= divided / remianing
    to = int(input('To how many decimal place:'))
    rounded= round(divided,to)
    return rounded
  except ZeroDivisionError:
    print('Error: Division by zero is not allowed.')
    division()

def quadractic_equation():
  kinds= ['1.factors', '2.Perfect square to fit the the equation']
  print(kinds)
  prob=int(input('What are you asked to solve for:'))


  if prob == 1:
    a= int(input('Enter the value of a: '))
    b= int(input('Enter the value of b: '))
    c= int(input('Enter the value of c: '))

    factors= (-b + (b**2 - 4*a*c)**0.5)/(2*a), (-b - (b**2 - 4*a*c)**0.5)/(2*a)
    return factors
  elif prob==2:
    print('Enter Zero if they don\'t have a value')
    a=int(input('Enter the coefficient of x**2:'))
    b=int(input('Enter the coefficient of x :'))
    c=int(input('Enter the constant value: '))
    if b==0:
      b= (4*a*c)**0.5
      return b
    elif c==0:
      c= b**2/(4 * a)
      return c
    elif a==0:
      a= b**2/(4 * c)
      return a


def factorials():
  fact= int(input('Enter the number b4 the !:'))
  return math.factorial(fact)

def area_of_cube():
  l= int(input('Enter the length: '))
  area= 6*l**2
  return area

def volume_of_cube():
  l= int(input('Enter the length: '))
  v= l**3
  return v

def volume_of_sphere():
  r= int(input('Enter the radius: '))
  v= (4/3)*math.pi*r**3
  return v

def area_of_sphere():
  r= int(input('Enter the radius: '))
  a= 4*math.pi*r**2
  return a

def area_of_cone():
  r= int(input('Enter the radius: '))
  h= int(input('Enter the height: '))
  l= int(input('Enter the slant height: '))
  if l==0:
     l= (r**2 + h**2)**0.5
     a= math.pi*r*(r+l)
  else:
    a= math.pi*r*(r+l)
  return a

def area_of_cylinder():
  r= int(input('Enter the radius: '))
  h= int(input('Enter the height: '))
  a= 2*math.pi*r(r + h)
  return a

def perimeters():
  kinds= ['1.Triangle', '2.Square','3.Rhombus','4.Trapezium', '5.Rectangle','6.Parallelogram', '7.Circle', '8.Cube', '9.Cuboid','10.sphere','11.cone','12.Cylinder' ]
  print(kinds)
  perm= int(input('Which shape do you want to work on?: '))
  if perm==1:
    print('Enter Zero if they don\'t have a value')
    l1= int(input('Enter the length the slant line on the left: '))
    l2=int(input('Enter the length of the second slant line:'))
    b= int(input('Enter the base: '))
    perimeter= l1 + l2 + b
  elif perm==2:
    l= int(input('Enter the length: '))
    d= int(input('Enter the diagonal: '))
    if d==0:
      perimeter= 4*l
    elif l==0:
      l= d/(2**.5)
      perimeter = 4 * l
    p= 4*l
  elif perm==3:
    d1= int(input('Enter the length of the first diagonal: '))
    d2= int(input('Enter the length of the second diagonal: '))
    l= int(input('Enter the length: '))
    if d1==0 and d2==0:
      perimeter= 4*l
    elif l==0:
      perimeter= (((d1/2)**2) + ((d2/2)**2))**0.5

  elif perm==4:
    a= int(input('Enter the length of the short Horizontal Line:'))
    b= int(input('Enter the length of the long hoizontal line'))
    c= int(input('Enter the length of the vertical line:'))
    d= int(input('Enter the length of the slant line:'))
    perimeter= a + b + c + d

  elif perm==5:
    l= int(input('Enter the length: '))
    b= int(input('Enter the breadth: '))
    d= int(input('Enter the diagonal: '))
    if d==0:
      perimeter= 2*(l+b)
    if l==0:
      l= (d**2 - b**2)**0.5
      perimeter= 2*(l+b)

    if b==0:
      b= (d**2 - l**2)** .5
      perimeter = 2 * (l + b)

  elif perm==6:
    l= int(input('Enter the length: '))
    b= int(input('Enter the breadth: '))
    perimeter= 2*(l+b)

  elif perm==7 or perm==10:
    r= int(input('Enter the radius: '))
    perimeter= 2* math.pi*r

  elif perm==8:
    l= int(input('Enter the length: '))
    perimeter= 12 * a

  elif perm==9:
    l= int(input('Enter the length: '))
    b= int(input('Enter the breadth: '))
    h= int(input('Enter the height: '))
    perimeter= 4*(l+b+h)

  elif perm==11:
    l1= int(input('Enter length of 1st slant side:'))
    l2= int(input('Enter length of 2nd slant side:'))
    r= int(input('Enter the radius: '))
    perimeter= 2* math.pi*r + (l1 + l2)

  elif perm==12:
    r= int(input('Enter the radius: '))
    h= int(input('Enter the height: '))
    perimeter= 2* math.pi*r + 2*h
  return perimeter

def perm_and_com():
    print(['1.permutation','2.Combination'] )
    spec= int(input('What do you want to work on?: '))
    if spec == 1:
      print('nPr')
      n= int(input('Enter the value of n: '))
      r= int(input('Enter the value of r: '))
      perm= math.factorial(n)/math.factorial(n-r)
      return perm

    elif spec == 2:
      print('nCr')
      n= int(input('Enter the value of n: '))
      r= int(input('Enter the value of r: '))
      comb= math.factorial(n)/(math.factorial(r)*math.factorial(n-r))
      return comb

def binomial_expansion():
  print('Coefficient will be given, you apply the variables accordingly from(x^n * y^(n-r)) to (x^(n-r) * y^r) ')
  print('(x+y)^n')
  x= int(input('Enter the value of x: '))
  y= int(input('Enter the coefficient of y:'))
  n= int(input('Enter the power,the value of n:'))
  r= int(input('Enter the value of r: '))
  expansion=[]
  if r==0:
    total=0
    for r in range(n+1):
      coeffficient=math.comb(n,r)*(x**(n-r))*(y**r)
      expansion.append(coeffficient)
    return expansion



if 'work' in globals():
  if work==1:
    def_area_2d = area_2d()
    print(def_area_2d)
  elif work == 2:
    def_addition = addition()
    print(def_addition)

  elif work == 3:
    def_substraction = substraction()
    print(def_substraction)

  elif work == 4:
    def_multiplication = multiplication()
    print(def_multiplication)

  elif work == 5:
    def_division = division()
    print(def_division)

  elif work == 6:
    def_quadractic_equation = quadractic_equation()
    print(def_quadractic_equation)

  elif work == 7:
    def_factorials = factorials()
    print(def_factorials)

  elif work == 8:
    def_area_of_cube = area_of_cube()
    print(def_area_of_cube)

  elif work == 9:
    def_area_of_sphere = area_of_sphere()
    print(def_area_of_sphere)

  elif work == 10:
    def_area_of_cone = area_of_cone()
    print(def_area_of_cone)

  elif work == 11:
    def_area_of_cylinder = area_of_cylinder()
    print(def_area_of_cylinder)

  elif work == 12:
    def_perimeters = perimeters()
    print(def_perimeters)

  elif work == 13:
    def_perm_and_com = perm_and_com()b
    print(def_perm_and_com)

  elif work == 14:
    def_binomial_expansion = binomial_expansion()
    print(def_binomial_expansion)