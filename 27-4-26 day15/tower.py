'''
    Tower if Hanoi --> recursion
'''
 
def towerHanoi(num, src, aux, dest):
    if num == 1:
        print(f'Move disk 1: from {src} --> {dest}')
        return
    towerHanoi(num - 1, src, dest, aux)
    print(f'Move disk {num}: from {src} --> {dest}')
    towerHanoi(num - 1,aux, src, dest)
 
 
if __name__ == '__main__':
    towerHanoi(3, 'SRC', 'AUX', 'DEST')
 