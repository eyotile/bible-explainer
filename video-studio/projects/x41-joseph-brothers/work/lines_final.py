# who, id, text, ref   (character lines are KJV, word for word, checked with tools/verse.py)
L = [
 ("joseph", "j_hook",  "I am Joseph; doth my father yet live?", "Genesis 45:3"),
 ("narr",   "n1",      "They can't answer. Years ago, these same men got rid of him.", ""),
 ("narr",   "n2",      "Their father gave Joseph a coat of many colours. His brothers tore it off him,", ""),
 ("narr",   "n3",      "threw him into an empty pit, and sold him for twenty pieces of silver.", ""),
 ("narr",   "n4",      "The torn coat went home, dipped in blood.", ""),
 ("narr",   "n5",      "In Egypt: a slave. A prisoner. Then Pharaoh's own ring, and a robe of fine linen.", ""),
 ("narr",   "n6",      "Now famine brings the brothers to bow before him. They don't know him.", ""),
 ("judah",  "u1",      "let thy servant abide instead of the lad a bondman to my lord; and let the lad go up with his brethren. For how shall I go up to my father, and the lad be not with me?", "Genesis 44:33-34"),
 ("narr",   "n7",      "The brother who sold him now offers himself for the youngest, Benjamin. And Joseph breaks.", ""),
 ("joseph", "j_out",   "Cause every man to go out from me.", "Genesis 45:1"),
 ("narr",   "n8",      "He weeps so loud, the whole palace hears.", ""),
 ("joseph", "j_near",  "Come near to me, I pray you. I am Joseph your brother, whom ye sold into Egypt.", "Genesis 45:4"),
 ("joseph", "j_grief", "Now therefore be not grieved, nor angry with yourselves, that ye sold me hither: for God did send me before you to preserve life.", "Genesis 45:5"),
 ("narr",   "n9",      "Years later, their father dies. The brothers fear he'll pay them back.", ""),
 ("joseph", "j_fear",  "Fear not: for am I in the place of God?", "Genesis 50:19"),
 ("joseph", "j_good",  "ye thought evil against me; but God meant it unto good.", "Genesis 50:20"),
 ("narr",   "n10",     "They tore off his coat to get rid of him. God put him in a royal robe, to save them.", ""),
]
if __name__ == "__main__":
    import collections
    c = collections.Counter()
    for w, i, t, r in L: c[w] += len(t)
    tot = sum(c.values())
    print(dict(c), "total", tot, "character share", round((tot - c["narr"]) / tot * 100), "%", "raw sec ~", round(tot / 12.5))
