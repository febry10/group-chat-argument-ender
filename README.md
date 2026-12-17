[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/febry10/group-chat-argument-ender/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/febry10/group-chat-argument-ender/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

# The One Reply That Ends Any Group-Chat Argument

A [make.fun](https://make.fun) bounty entry:
**"The One Reply That Ends Any Group-Chat Argument"**
([bounty page](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)).

One deadpan message that ends a heated group chat cold: the one person
nobody wants to disappoint has read everything, said nothing, and is now
deciding the consequences.

## The reply

> Update: Mom has read all 214 messages, said nothing, and is now deciding the seating plan.

16 words, 90 characters — within the 1–280 character gate.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic)
writes that single reply to `/output/entry.txt`, with a defensive gate
check (non-empty, at most 25 words, 1–280 bytes UTF-8).

```sh
python3 -P -s main.py
cat /output/entry.txt
```
