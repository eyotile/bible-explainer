L = [
("N","He was the only one brave enough to step out of the boat… and the only one who sank."),
("N","That night, Jesus sent his disciples across the sea without him, and went up a mountain to pray."),
("D","Peter! The wind is against us!"),
("P","Hold on! Keep pulling! Don't let go!"),
("N","In the fourth watch of the night, they saw someone… walking on the water."),
("D","It is a spirit!"),
("J","Be of good cheer; it is I; be not afraid."),
("P","Lord, if it be thou, bid me come unto thee on the water."),
("J","Come."),
("N","One word. And Peter stepped over the side."),
("P","I'm walking… I'm walking on the water!"),
("N","Until he looked at the wind."),
("P","Lord, save me!"),
("N","And immediately Jesus stretched forth his hand, and caught him."),
("J","O thou of little faith, wherefore didst thou doubt?"),
("D","The wind… it stopped."),
("D","Of a truth thou art the Son of God."),
("N","The wind was there when Peter stepped out. He began to sink when he looked at the wind, instead of at Jesus."),
("N","Maybe your storm is loud tonight. Keep your eyes on him. And if you start to sink, his hand is already reaching."),
("J","(reused) be not afraid."),
]
import collections
c=collections.Counter(); w=collections.Counter()
for who,t in L: c[who]+=len(t); w[who]+=len(t.split())
tot=sum(c.values()); print(c, w, "total chars",tot,"words",sum(w.values()))
print("character share by chars: %.0f%%"%(100*(tot-c['N'])/tot))
print("est sec at 11.5 cps:", tot/11.5)
for k in c: print(k, c[k], "credits≈%.2f"%(c[k]*0.0027))
