# IG-Unfollowers

Python script to show you who unfollowed you because you aren't anyone's fan. Can be run via terminal or by clicking the link below: 
https://ranj04.github.io/IG-Unfollowers/


## Table of Contents
- [Overview](#overview)
- [Getting Your Instagram Files](#getting-your-instagram-files)
- [Requirements](#requirements)
- [Usage](#usage)
- [Examples](#examples)
- [Ignore List](#ignore-list)
- [Output](#output)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---
## TLDR: 
How It Works (Brief)

Extracts usernames from Instagram profile links (including `instagram.com/_u/<username>` links) in HTML or JSON, and from the `value`, `title` and `username` fields in JSON.

Normalizes to lowercase; strips @ and trailing /.

Accepts usernames matching ^[a-zA-Z0-9._]{1,30}$.

Ignores non-profile paths like /p/, /reel/, /stories/, /explore/, etc.

Computes set diffs:

unfollowers = following − followers

fans = followers − following

mutuals = followers ∩ following


## Overview
IG-Unfollowers compares the "following" and "followers" lists from your official Instagram data export and tells you:
- **Unfollowers**: accounts you follow that don't follow you back
- **Fans**: accounts that follow you that you don't follow back
- **Mutuals**: accounts you follow that follow you back

It comes in two forms:
- `foll.py`, a Python command-line script (standard library only)
- the website (`index.html`), which runs in your browser and accepts the export ZIP or the individual files

What it does **not** do: it never logs in to Instagram, calls any Instagram API or sends your data anywhere. It only reads the export files you give it, so it can only be as current as your export.

## Getting Your Instagram Files
Step-by-step to download Followers & Following export.
Profile menu → More → Your activity → Download your information

You’ll be taken to Accounts Center → Download or transfer information

Select your account → Some of your information

Choose Followers & Following → Download to device

Pick a date range (e.g., All time) and submit

When your ZIP arrives, unzip it and locate the Followers and Following files (often HTML; sometimes JSON). They are usually in a `followers_and_following` folder:

following.html or following.json (people you follow)

followers_1.html or followers_1.json (people who follow you). Large accounts get several files: followers_1, followers_2, ... Pass all of them.

The website accepts the whole ZIP, or you can select the following and followers files (including every followers_N file) at once.

Tip: If you’re unsure which is which, open the file in a browser and skim the headings — Instagram labels them clearly.

## **IF using website to upload files ignore terminal instructions, or else refer below

## Requirements
- Python 3.8+
- No third-party packages. `pyproject.toml` declares an optional `html-parsing` extra (beautifulsoup4); `foll.py` imports it if present but the parser doesn't use it yet, so you don't need it.

## Usage
```bash
python3 foll.py -i following.html -e followers_1.html [followers_2.html ...] \
  [--csv results.csv] [--json results.json] \
  [--print all|unfollowers|fans|mutuals|summary] [--sort] [--ignore ignore.txt]
```

### Flags

| Flag | What it does |
|---|---|
| `-i`, `--following` | One or more following export files (people you follow), HTML or JSON. Multiple files are merged. |
| `-e`, `--followers` | One or more followers export files (people who follow you), HTML or JSON. Multiple files are merged. |
| `--csv FILE` | Also write the results as CSV with columns `category,username`. |
| `--json FILE` | Also write the results as JSON with keys `unfollowers`, `fans`, `mutuals` and `counts`. |
| `--print MODE` | What to print: `summary` (default), `all`, `unfollowers`, `fans` or `mutuals`. |
| `--sort` | Sort the printed lists alphabetically. |
| `--ignore FILE` | Leave out the usernames listed in FILE (see [Ignore List](#ignore-list)). |
| `--selftest` | Run the built-in self-test and exit (prints `SELFTEST OK` on success). |

## Examples
```bash
python3 foll.py -i following.html -e followers_1.html
python3 foll.py -i following.json -e followers_1.json followers_2.json --print all --sort --ignore ignore.txt
python3 foll.py --selftest
```

On Windows, use `py` if `python3` isn't found:
```bash
py foll.py -i following.html -e followers_1.html
```

## Ignore List

One username per line (case/@ ignored).
Create a simple text file (e.g., ignore.txt) with one username per line.
@ and case don’t matter — everything is normalized.

@brand_account
Famous.Person
some_celeb

Run with:

python3 foll.py -i following.html -e followers.html --ignore ignore.txt

## Output

Sample output (illustrative numbers):
```
Summary:
  Following : 123
  Followers : 110
  Mutuals   : 95
  Unfollowers (not following back): 28
  Fans (you don't follow back)   : 15

Unfollowers — you follow them, they don't follow back (28):
  https://instagram.com/alice
  https://instagram.com/example_user
  ...

Fans — they follow you, you don't follow back (15):
  https://instagram.com/cara
  ...

Mutuals — you follow each other (95):
  https://instagram.com/bob
  ...
```

## Troubleshooting

Common issues and fixes:

“Extracted 0 usernames”

Verify you’re using the export files, not a web page you saved manually.

If you received JSON, use the JSON files.

Try --print all to see more.

Still stuck? Share a minimal, redacted snippet in an issue.


## Windows: python3 not found

Use py instead: py foll.py -i following.html -e followers.html.

Encoding errors

Files are opened as UTF-8 with error-ignore; this usually avoids crashes. If you hit issues, report the filename and a tiny snippet.


## FAQ

Q: Why not just use the Instagram API?
A: The official API requires app approval and user auth for this data, and often doesn’t cover follower lists at the needed scope. This tool works from your official export, fully offline.

Q: Will this ban my account?
A: No. It doesn’t log in or automate anything. It only reads files you download from Instagram.

Q: My export is JSON. Is that okay?
A: Yes. Pass the JSON files to -i and -e. The tool auto-detects formats.

Q: Some accounts are missing or look wrong.
A: Make sure you pointed to the correct files. If Instagram changed the export layout, open an issue with a tiny (redacted) snippet and we’ll update the parser.

Q: Can I check only unfollowers?
A: Use --print unfollowers. For everything, use --print all.

## Contributing

PRs welcome. If IG changes export format, open an issue with a tiny redacted snippet.

## License

MIT. See [LICENSE](LICENSE).
