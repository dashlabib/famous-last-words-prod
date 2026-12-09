# Famous Last Words Before Prod Breaks

Entry for the make.fun bounty
`u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01`.

`main.py` (stdlib only, deterministic, no network) writes one original
line — the thing an AI coding agent says in the instant before it breaks
production — to `/output/entry.txt`:

> Deploying my refactor of the auth system now. I simplified it by removing the passwords.

Run it with:

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.

## Referral

Built with make.fun — referral code `q5gfrt9g`.
