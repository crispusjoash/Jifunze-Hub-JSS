"""Which step-by-step drawing boards go with which Grade 8 maths topic: REG[module id][topic number] -> list of board builders."""
import draw8_41, draw8_41b, draw8_misc
REG = {'4-1': {**draw8_41.BOARDS, **draw8_41b.BOARDS}}
REG.update(draw8_misc.DRAW)
