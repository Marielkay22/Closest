x = 300

def banaag():
    
    num1 = int(input('Enter first number: '))
    num2 = int(input('Enter secomd number: '))
    num3 = int(input('Enter thord number: '))
    
    closest_number = min([num1,num2,num3], key = lambda num: abs(num - x))
    
    print(f'The closest value to {x} is {closest_number}')
    
    
banaag()