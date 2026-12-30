# AI Business Analyst

When orders drop, a dashboard tells you that it happened but not why. Somebody still has to dig through the data to find the reason, and that can take hours.

I'm building a tool that does the first round of digging. It will check the numbers every day, notice when something looks off, look for the cause, and write up what it found along with the queries it ran, so you can check its work.

It's early days. Right now this repo is just the project setup.

## The data

I'm using the public Olist dataset, which has around 100,000 real orders from a Brazilian marketplace between 2016 and 2018. It doesn't cover ad spend or stock levels, so I'll generate those later and label them as simulated. The company in the project is made up.

The CSV files aren't in this repo. See [data/README.md](data/README.md) for where to get them.

## Running it

I'm on Python 3.12.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m pytest
```

## What's next

- [ ] v0.1: get the data into PostgreSQL and explore it with SQL
- [ ] v0.2: load new data daily and flag unusual changes
- [ ] v0.3: the agent that investigates them, plus a way to measure how often it's right
- [ ] v0.4: logins, permissions and Slack alerts
- [ ] v1.0: dashboard and a live version
