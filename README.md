# reddit-qa-account-gen

Procedural script to generate Reddit QA test accounts and follow subreddits.

## Setup

```bash
pip install -r requirements.txt
playwright install chromium
```

## Run

```bash
python main.py
```

Creates a random `qa_*` account on Reddit and joins a random selection of subreddits.
