L = [
("N","Before Bethlehem… before the stars… before time… there was the Word."),
("N","In the beginning was the Word, and the Word was with God, and the Word was God."),
("J","Verily, verily, I say unto you, Before Abraham was, I am."),
("N","In him was life; and the life was the light of men."),
("N","And the light shineth in darkness; and the darkness comprehended it not."),
("N","And then… the Light came down."),
("J","For I came down from heaven, not to do mine own will, but the will of him that sent me."),
("N","And the Word was made flesh, and dwelt among us."),
("N","He came unto his own, and his own received him not."),
("B","Behold the Lamb of God, which taketh away the sin of the world."),
("B","This is he of whom I said, After me cometh a man which is preferred before me: for he was before me."),
("J","I am the light of the world: he that followeth me shall not walk in darkness, but shall have the light of life."),
("N","But as many as received him, to them gave he power to become the sons of God."),
("J","I am come a light into the world, that whosoever believeth on me should not abide in darkness."),
]
import collections
c=collections.Counter()
for who,t in L: c[who]+=len(t)
tot=sum(c.values()); print(dict(c),"total",tot,"character share %.0f%%"%(100*(tot-c['N'])/tot))
