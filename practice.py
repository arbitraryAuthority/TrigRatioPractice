##use "`" as the square root symbol
from math import nan, pi, radians, sin, cos, tan, pow, sqrt
from random import randrange
ratios=["sin","cos","tan","csc","sec","cot"]
angles=["0","π/6", "π/4", "π/3", "π/2","2π/3","3π/4","5π/6","π","7π/6","5π/4","4π/3","3π/2","5π/3","7π/4","11π/6","2π"]
degrees=[0,30,45,60,90,120,135,150,180,210,225,240,270,300,315,330,360]
ratio=ratios[randrange(len(ratios)-1)]
angleIndex=randrange(len(angles)-1)
thetaText= angles[angleIndex]
thetaValue=radians(degrees[angleIndex])
ratio=ratios[randrange(len(ratios)-1)]
realAns=nan

print("What is "+ ratio +"(" + thetaText + ")?")
ans=input()
if (ratio=="sin"):
    realAns=sin(thetaValue)
elif(ratio=="cos"):
    realAns=cos(thetaValue)
elif(ratio=="tan"):
    realAns=tan(thetaValue)
elif(ratio=="csc"):
    realAns=pow(sin(thetaValue), -1)
elif(ratio=="sec"):
    realAns=pow(cos(thetaValue), -1)
else:
    realAns=pow(tan(thetaValue), -1)


if(realAns==0.7071067811865474):
    realAns="`2/2"
elif(realAns==-1.0):
    realAns="-1"
elif(realAns==1.0):
    realAns="1"
elif(realAns==1.9999999999999996):
    realAns="2"
elif(realAns==-1.9999999999999996):
    realAns="-2"
elif(realAns==1.0000000000000004):
    realAns="1"
elif(realAns==-1.0000000000000004):
    realAns="-1"
elif(realAns==1.414213562373095):
    realAns="`2"
elif(realAns==sqrt(3)/2):
    realAns="`3/2"
elif(realAns==sqrt(3)):
    realAns="`3"
elif(realAns==2/sqrt(3)):
    realAns=="2`3/3"
elif(realAns==sqrt(3)/3):
    realAns="`3/3"
elif(realAns==1.1547005383792517):
    realAns="2`3/3"
elif(realAns==0.4999999999999998):
    realAns="1/2"#next lines are negatives    
elif(realAns==-0.7071067811865474):
    realAns="-`2/2"
elif(realAns==-1.4142135623730954):
    realAns="-`2"
elif(realAns==1.4142135623730947):
    realAns="`2/2"
elif(realAns==-1.4142135623730947):
    realAns="-`2/2"
elif(realAns==sqrt(3)/-2):
    realAns="-`3/2"
elif(realAns==sqrt(3)*-1):
    realAns="-`3"
elif(realAns==-2/sqrt(3)):
    realAns=="-2`3/3"
elif(realAns==-1*sqrt(3)/3):
    realAns="-`3/3"
elif(realAns==-1.1547005383792517):
    realAns="2`3/3"
elif(realAns==-0.4999999999999998):
    realAns="-1/2"


if(ans==realAns):
    print("Correct")
else:
    print("Incorrect")
    print(realAns)
