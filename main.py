import os

LINE = "My GPS announced 'you have arrived' while I was still in my own driveway. Nine years of updates and it still thinks the destination is the hardest part."
# A navigation joke with a resigned twist: the tech arrives before the person does.

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(LINE)

if __name__ == '__main__':
    main()
