# SecurePass

A small offline tool to generate strong passwords and check existing ones. Python 3.8+, no extra packages.

## Use

```bash
python securepass.py generate
python securepass.py generate --length 24
python securepass.py check
```

## Security choices

- Uses Python's `secrets` module, made for cryptographic randomness.
- Hidden input, so passwords stay out of the screen and shell history.
- Nothing is saved, logged or sent over the network.

## Limits

The strength rating is a rough estimate. It knows only a few common passwords and does not check data breaches.

## Test

```bash
python -m unittest discover -s tests -t .
```
