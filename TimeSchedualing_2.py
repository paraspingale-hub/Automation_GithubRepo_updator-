#in this code the execution waits till the clock hits 5:45pm 

import schedule
import time
from datetime import datetime

def job ():
    print("This is the job to be done:")
    
now = datetime.now()
current_time= now.strftime("%H:%M")



    
    
while datetime.now().strftime("%H:%M") != "17:45":
    if(current_time == ("17:45")):
        print("Job done time: " , datetime.now())
    
    
    
    





#
    
    
    
