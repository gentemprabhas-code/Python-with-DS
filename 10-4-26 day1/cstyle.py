var = 100
print('C style: var: %20d, var: %-19o  var: %7X' % ( var, var, var))
id, name,sal = 1001,'Sudhakar Palanivelu', 15000.92
print('1. id: %10d, name: %25s  sal: %10.2f' % (id, name, sal))
print('2. id: %-10d, name: %-25s  sal: %-10.2f' % (id, name, sal))
 


id, name,sal = 1001,'Sudhakar Palanivelu', 15000.92
print(f'1. id: {id:10}, name: {name:25}  sal: {sal:10.2f}')
print(f'2. id: {id:<10}, name: {name:<25}  sal: {sal:<10.2f}')
print(f'3. id: {id:>10}, name: {name:>25}  sal: {sal:>10.2f}')
print(f'4. id: {id:^10}, name: {name:^25}  sal: {sal:^10.2f}')
 