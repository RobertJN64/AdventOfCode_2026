import util
import itertools
import math

def execute_button(prev_v: int, button: str):
    if '*' in button:
        return prev_v * int(button.removeprefix('*'))
    if '/' in button:
        return math.floor(prev_v / int(button.removeprefix('/')))
    if '->' in button:
        a, b = button.split('->')
        return int(str(prev_v).replace(a, b))
    if button == 'oct':
        return int(oct(prev_v).removeprefix('0o'))
    if button == 'bksp':
        new_v = str(prev_v)[:-1]
        if new_v == '':
            new_v = '0'
        return int(new_v)

    # [A]
    if prev_v == 0:
        prev_v_str = ''
    else:
        prev_v_str = str(prev_v)
    return int(prev_v_str + button)

    
def main():
    with open("Day05/day05.txt") as f:
        buttons = [b.replace('[', '').replace(']', '') for b in f.read().strip().split(" ")]

    unchecked = set([0])
    checked = set()

    while unchecked:
        start_v = unchecked.pop()
        checked.add(start_v)

        for button in buttons:
            new_v = execute_button(start_v, button)
            if len(str(new_v)) <= 4:
                if new_v not in checked:
                    unchecked.add(new_v)

    
    print(sum(checked))
