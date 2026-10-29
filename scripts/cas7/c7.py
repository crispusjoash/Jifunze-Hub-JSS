"""Small helper so each Grade 7 Creative Arts and Sports module stays compact."""

def topic(name, b1, b2, prac, rev, ex, quiz):
    return dict(name=name, beats=[b1, b2], prac=prac, rev=rev, ex=ex, quiz=quiz)
