for z in range(0,10):
    if (2*z)%10==2:
        for y in range(1,10):
            if(2*z//10+y+z)%10==3:
               for x in range(1,10):
                   if x+y+(2*z//10+y+z)//10==5:
                       print("x=",x,"y=",y,"z=",z)
                     