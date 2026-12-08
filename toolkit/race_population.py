import sys; sys.path.insert(0,"/home/user/youtube")
from racelib import *
race("race_population","/home/user/youtube/data/pop.json","Most Populated Countries","Total population, 1960 to 2024",1960,2024,
 intro=["The most populated countries on Earth, from nineteen sixty to today.","Watch India."],
 outro=["In twenty twenty two, India passed China.","China is no longer number one.","Follow for more."],
 events=[(2022,"INDIA PASSES CHINA",GOLD)],highlight="IND")
