print('First Day of Development Program')

# Print a large banner for the given text. This uses pyfiglet if available,
# otherwise falls back to a simple boxed banner.

def print_banner(text: str) -> None:
    try:
        import pyfiglet
        banner = pyfiglet.figlet_format(text)
        print(banner)
    except Exception:
        # Simple fallback: center text inside a padded box
        lines = text.splitlines()
        width = max(len(line) for line in lines)
        pad = 4
        total = width + pad * 2
        border = '*' * (total + 2)
        print(border)
        for line in lines:
            print('*' + ' ' * pad + line.center(width) + ' ' * pad + '*')
        print(border)


if __name__ == '__main__':
    # Primary banner text
    print_banner('Hi, Rahul Kesarwani')