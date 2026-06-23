"""
cli-password-gen
A fast, secure command-line password generator.
Usage: python main.py [--length 20] [--count 5] [--no-symbols] [--no-numbers]
"""

import secrets
import string
import argparse
import json
import sys


def generate(
    length: int = 16,
    use_upper: bool = True,
    use_lower: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    exclude_ambiguous: bool = False,
) -> str:
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+[]{}|;:,.<>?"

    if exclude_ambiguous:
        for char in "0O1lI":
            pool = pool.replace(char, "")

    if not pool:
        print("[error] no character set selected")
        sys.exit(1)

    while True:
        pwd = "".join(secrets.choice(pool) for _ in range(length))
        has_upper  = any(c in string.ascii_uppercase for c in pwd) if use_upper else True
        has_lower  = any(c in string.ascii_lowercase for c in pwd) if use_lower else True
        has_digit  = any(c in string.digits for c in pwd) if use_digits else True
        has_symbol = any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in pwd) if use_symbols else True
        if has_upper and has_lower and has_digit and has_symbol:
            return pwd


def strength(password: str) -> str:
    score = 0
    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1
    if any(c in string.ascii_uppercase for c in password): score += 1
    if any(c in string.ascii_lowercase for c in password): score += 1
    if any(c in string.digits for c in password): score += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password): score += 1
    if score <= 2: return "weak"
    if score <= 4: return "medium"
    return "strong"


def main():
    parser = argparse.ArgumentParser(description="Secure password generator")
    parser.add_argument("--length",    type=int, default=16,  help="Password length (default: 16)")
    parser.add_argument("--count",     type=int, default=1,   help="Number of passwords (default: 1)")
    parser.add_argument("--no-upper",  action="store_true",   help="Exclude uppercase letters")
    parser.add_argument("--no-lower",  action="store_true",   help="Exclude lowercase letters")
    parser.add_argument("--no-digits", action="store_true",   help="Exclude digits")
    parser.add_argument("--no-symbols",action="store_true",   help="Exclude symbols")
    parser.add_argument("--no-ambiguous", action="store_true",help="Exclude ambiguous chars (0,O,1,l,I)")
    parser.add_argument("--json",      action="store_true",   help="Output as JSON")
    args = parser.parse_args()

    passwords = [
        generate(
            length=args.length,
            use_upper=not args.no_upper,
            use_lower=not args.no_lower,
            use_digits=not args.no_digits,
            use_symbols=not args.no_symbols,
            exclude_ambiguous=args.no_ambiguous,
        )
        for _ in range(args.count)
    ]

    if args.json:
        output = [{"password": p, "strength": strength(p)} for p in passwords]
        print(json.dumps(output, indent=2))
    else:
        for pwd in passwords:
            print(f"  {pwd}  [{strength(pwd)}]")


if __name__ == "__main__":
    main()
