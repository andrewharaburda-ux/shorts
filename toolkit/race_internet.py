import sys; sys.path.insert(0,"/home/user/youtube")
from racelib import *
race("race_internet","/home/user/youtube/data/netusers.json","Most People Online","Internet users by country (estimated)",1993,2024,
 intro=["Which country has the most people online?","Watch what happens."],
 outro=["In the nineties, America ruled the internet.","Now China has over a billion users online.","Follow for more."],
 events=[(2008,"CHINA PASSES THE USA",RED),(2019,"INDIA PASSES THE USA",GOLD)],
 source="World Bank data: internet use % x population",highlight="CHN")
