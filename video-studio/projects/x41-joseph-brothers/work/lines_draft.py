# who, id, text  (KJV lines verified with tools/verse.py)
L = [
 ("joseph", "j_hook",  "I am Joseph; doth my father yet live?"),                                   # Gen 45:3
 ("narr",   "n1",      "No one answers. More than twenty years ago, these same men got rid of him."),
 ("narr",   "n2",      "Their father loved Joseph most, and gave him a coat of many colours. So his brothers tore it off him,"),
 ("narr",   "n3",      "threw him into an empty pit, and sold him for twenty pieces of silver."),
 ("narr",   "n4",      "Then they dipped the coat in goat's blood, and let their father think he was dead."),
 ("narr",   "n5",      "In Egypt, Joseph was a slave. Then a prisoner. Then, in one day, Pharaoh put his own ring on Joseph's hand and dressed him in fine linen."),
 ("narr",   "n6",      "Now famine drives the brothers to Egypt for bread. They bow to the governor, and they have no idea who he is."),
 ("judah",  "u1",      "let thy servant abide instead of the lad a bondman to my lord; and let the lad go up with his brethren."),  # Gen 44:33
 ("narr",   "n7",      "The brother who once sold Joseph now offers himself, to save the youngest, Benjamin. And Joseph breaks."),
 ("joseph", "j_out",   "Cause every man to go out from me."),                                     # Gen 45:1
 ("narr",   "n8",      "He weeps so loud, the whole palace hears it."),
 ("joseph", "j_near",  "Come near to me, I pray you. I am Joseph your brother, whom ye sold into Egypt."),   # Gen 45:4
 ("joseph", "j_grief", "Now therefore be not grieved, nor angry with yourselves, that ye sold me hither: for God did send me before you to preserve life."),  # Gen 45:5
 ("narr",   "n9",      "Years later their father dies, and the brothers are afraid again. Surely now he will pay them back."),
 ("joseph", "j_fear",  "Fear not: for am I in the place of God?"),                                # Gen 50:19
 ("joseph", "j_good",  "ye thought evil against me; but God meant it unto good."),                 # Gen 50:20
 ("narr",   "n10",     "They tore off his coat to be rid of him. God put a robe on him to save them."),
]
import collections
c = collections.Counter()
for w, i, t in L: c[w] += len(t)
tot = sum(c.values())
print(dict(c), "total", tot, "chars share", round((tot - c["narr"]) / tot * 100), "%", "est sec", round(tot / 12.5))
