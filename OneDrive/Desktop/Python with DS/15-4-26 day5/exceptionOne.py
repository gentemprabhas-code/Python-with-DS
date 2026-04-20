try:
    num = int(input('Enter a num: '))
except:
    print('exception Occurred/Raised --> Handled here')
else:
    print(f'Num Entered is : {num}')
 
print('program continues...')