import math
print('hello!')
print('I can find the area of any triangle of sides are given.')
try:
	a=float(input('Enter first side of triangle:'))
	b=float(input('Enter 2nd side of triangle:'))
	c=float(input('Enter 3rd side of triangle:'))
	if a+b>c and a+c>b and b+c>a :
		s=(a+b+c)/2
		area= math.sqrt(s*(s-a)*(s-b)*(s-c))
		print('area =',round(area,2),'unit\u00b2')
		print('thanks for using me!')
	else :
		print('These sides cannot foam triangle')
except ValueError:
	print('error! please inter valid numbers')
