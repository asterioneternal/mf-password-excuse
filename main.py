from pathlib import Path
LINE = "Can't log in again \u2014 I changed my password to something unforgettable, my daughter's birthday, then forgot which daughter's."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
