"""Regression: detached fraction labels and off-board text must survive export."""
import tempfile
from pathlib import Path
from PIL import Image, ImageChops
from mathdraw import frames

with tempfile.TemporaryDirectory() as directory:
    board = {'beats': [
        {'say': 'Write the fraction', 'ops': [
            {'o': 'w', 't': '5', 'x': -30, 'y': 80, 's': 46, 'c': 'blue'},
            {'o': 'ln', 'a': [400, 300], 'b': [700, 300], 'c': 'orange'}]},
        {'say': 'Find its reciprocal', 'clear': True, 'ops': [
            {'o': 'w', 't': '1/5 reciprocal', 'x': 1260, 'y': 670, 's': 46, 'c': 'green'},
            {'o': 'ln', 'a': [400, 300], 'b': [700, 300], 'c': 'orange'}]}]}
    result = frames(board, 'bounds', directory, maxw=2000)
    for index, (name, _, _) in enumerate(result):
        with Image.open(Path(directory) / (name + '.png')) as image:
            bounds = ImageChops.difference(image.convert('RGB'), Image.new('RGB', image.size, 'white')).getbbox()
            assert bounds and min(bounds[:2]) > 10
            assert bounds[2] < image.width - 10 and bounds[3] < image.height - 10
            pixels = list(image.convert('RGB').getdata())
            colored = (sum(1 for r, g, b in pixels if b > r + 60 and b > g + 40) if index == 0
                       else sum(1 for r, g, b in pixels if g > r + 50 and g > b + 40))
            assert colored > 100, 'Detached or out-of-board text disappeared'
    assert board['beats'][0]['ops'][0]['x'] == -30, 'Exporter mutated lesson coordinates'
print('PASS: detached fractions, top labels, earlier frames, outside-canvas labels, white margins, source preservation')
