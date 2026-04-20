'''
    Usage of os Package.
'''
 
import os
 
path = '.'
print(os.path.abspath(path))
print(path)
 
newPath = os.path.join(path, 'day5')
print(newPath)
print(os.path.abspath(newPath))
print(os.path.exists(newPath))
print(os.path.isfile(newPath))
print(os.path.isdir(newPath))
 
