L = [
("narrator","Baby Jesus had some surprise visitors. Can you guess who came first?"),
("pip","Hi, I'm Pip! Who came to see Baby Jesus first? Shepherds… or wise men?"),
("narrator","Out in the fields, shepherds watched their sheep. Then… an angel!"),
("angel","Fear not: for, behold, I bring you good tidings of great joy… For unto you is born this day in the city of David a Saviour, which is Christ the Lord."),
("shepherd","Let us now go even unto Bethlehem, and see this thing which is come to pass!"),
("narrator","So they came with haste, and found the baby in a manger."),
("joseph","Welcome, friends! Come in, come and see him."),
("mary","Shh… he's sleeping. His name is Jesus."),
("shepherd","It's just as the angel told us!"),
("narrator","Later, wise men followed a star from the east."),
("wise","Where is he that is born King of the Jews? for we have seen his star in the east, and are come to worship him."),
("narrator","The star stopped over a house. No manger now. Jesus was a young child!"),
("mary","Welcome! You came such a long way to see him."),
("pip","Quiz time again! Count with me: how many kinds of gifts did they bring?"),
("narrator","They fell down and worshipped him."),
("narrator","Shepherds and wise men. Near and far. Jesus came for everyone!"),
("pip","Which visitor would you be? Comment your emoji!"),
]
from collections import Counter
c=Counter()
for w,t in L: c[w]+=len(t)
tot=sum(c.values()); ch=tot-c['narrator']
print(c, tot, 'chars %.0f%%'%(100*ch/tot), 'credits %.2f'%(tot*0.0027))
