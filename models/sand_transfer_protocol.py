# DO NOT TOUCH
import math, random, re

bugs = True
working = False

men = ["Bob", "Steve", "Jerry", "Eggsntoast", "The Mad Deadly Worldwide Communist Gangster Computer God", "Isaact"
       "Chinless man"]

def generate_dooblitron_particles(funny:float):
    for i in range(abs(int(funny+2))):
        print("piss" * int(funny))
        dooblify(funny-1)
    return generate_fanfiction(funny*math.e*math.pi)

def dooblify(chudnum:float):
    chudnum -= math.pi
    if chudnum > 3:
        generate_dooblitron_particles(chudnum-10)
    else:
        for i in range(abs(int(chudnum))):
            funfu = generate_fanfiction(chudnum*math.pi, generate_fanfiction(chudnum*math.pi, generate_fanfiction(chudnum*math.pi)))
            foo = funfu.replace("a", "").replace("b", "").replace("c", "").replace("d", "")
            print(foo)

def generate_fanfiction(seed:float, guys=None):
    random.seed(seed)
    guy1 = random.choice(men) if guys == None else guys
    guy2 = random.choice(men) if guys == None else guys
    with open("shrek.txt", "r") as f:
        for i in range(random.randint(1, 100)):
            f.seek(random.randint(0, 1000))
        script = f.read(random.randint(100, 200))
    fanfic = re.sub(r"princess|fiona", guy1, script, flags=re.IGNORECASE)
    fanfic2 = re.sub(r"shrek|ogre", guy2, fanfic, flags=re.IGNORECASE)
    return fanfic2

#generate_dooblitron_particles(1000)
#test