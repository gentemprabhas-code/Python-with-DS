def funOne(x, y, z=100, *a):
    print(f'x: {x}  y: {y}  z: {z}  a: {a}')
 
funOne(10,20)
funOne(10,20,30,31,32,33,34)