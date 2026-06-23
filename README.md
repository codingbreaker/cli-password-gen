# cli-password-gen

Fast, secure command-line password generator using Python's `secrets` module.

## Usage

```bash
python main.py                          # 1 password, 16 chars
python main.py --length 24             # custom length
python main.py --count 10              # generate 10 passwords
python main.py --no-symbols            # letters + numbers only
python main.py --no-ambiguous          # exclude 0, O, 1, l, I
python main.py --count 5 --json        # output as JSON
```

## Output

```
  Xk#9mP$vLq2@nRwE  [strong]
```

## Strength levels

| Level | Criteria |
|-------|---------|
| weak | short, limited charset |
| medium | decent length and variety |
| strong | 16+ chars, all character types |

## Requirements

Python 3.8+ — stdlib only, no dependencies.
