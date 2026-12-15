from pyscript import display
from js import prompt

"""
userinput = int(prompt("Enter a number:"))

if userinput > 0:
   pass #display("ITS A POSITIVE NUMBER!!")
   

else:
   display("Not even close...")
""
""

""
light = str(prompt("Enter the color of stoplight: "))
l = light.lower
if l == "green":
    display("Go")
elif l == "yellow":
    display("Slow down")
elif l == "red":
    display("Stop")
"""
"""
x=4
y=4
z=8
if x==z and y==z:
    display("x equals to y")
elif x>y and y<z:
    display("y is greater than z")
else:
    display("y is less than z")
"""
Month= str(prompt("Enter month:"))
Day=int(prompt("Enter day"))

if Month=="December" or Day==15:
    display("Today is Tuesday!")
else:
    display("Today is not Tuesday!")
