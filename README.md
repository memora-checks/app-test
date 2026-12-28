# Memora Checks app: test

This repository is a test of the Memora Checks app for GitHub, which signs the comment that [Memora Checks](https://github.com/danielfullsite/memora-checks) leaves on a pull request. The shop is invented: it has five help pages and ten questions. Nothing here is a real store, customer or policy.

- `docs/` holds five short help pages.
- `shop/search.py` finds the page that answers a question.
- `retrieval-check/questions.json` holds ten questions and the page each one should find.

On every pull request, GitHub asks the ten questions on the main branch and on the change. If a question stops finding its page, one comment says which one, what it found before and what it finds now. If nothing changes, there is no comment.

The app is private and still being tested. To see Memora Checks at work, go to [memora-demo](https://github.com/danielfullsite/memora-demo).
