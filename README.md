# The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/Totoiswanto23/cat-sat-on-shoes-3ad4f1eb/rank.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)
[![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb/Totoiswanto23/cat-sat-on-shoes-3ad4f1eb/reward.svg)](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb)

A tiny pure-stdlib Python program for the make.fun bounty
[The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes](https://make.fun/bounty/u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb).

It writes one excuse line under 160 characters to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validating the one-line cap before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
