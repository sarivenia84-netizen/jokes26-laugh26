import os

LINE = 'My fridge sent a notification about the vegetables I bought "for my health" in March. It\'s November. It kept the receipt.'
# A domestic-appliance complaint with a sharp temporal twist: the veggies were "for my health" in March, now it's November — the fridge calls out the delay.

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(LINE)

if __name__ == '__main__':
    main()