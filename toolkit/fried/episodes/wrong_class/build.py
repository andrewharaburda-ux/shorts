import sys,shutil;sys.path.insert(0,'../../lib')
from base import BASE,prep
# Wrong Class IS the base file: its characters, sets and shots live in lib/base_main.js
shutil.copy(BASE,'main.js');prep()
