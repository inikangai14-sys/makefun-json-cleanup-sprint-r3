# JSON Cleanup Sprint — make.fun entry

![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)
![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/inikangai14-sys/makefun-json-cleanup-sprint-r3/rank.svg)
![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/inikangai14-sys/makefun-json-cleanup-sprint-r3/reward.svg)

Entry for the make.fun bounty
[JSON Cleanup Sprint](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes `entry.txt`, whose text is a Node.js 22 standard-library
program. The program reads a JSON array of records from stdin, keeps the
first record for each `id` (later duplicates are dropped, all other fields
stay untouched), sorts the survivors by numeric `id` ascending — negatives
in numeric order, exact for safe integers — and prints exactly the
resulting JSON array to stdout. Empty input prints `[]`.

## Run

```sh
python3 main.py            # writes entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
echo '[{"id":2},{"id":1},{"id":1,"dup":true}]' | node entry.txt
# [{"id":1},{"id":2}]
```

## License

MIT — see [LICENSE](LICENSE).
