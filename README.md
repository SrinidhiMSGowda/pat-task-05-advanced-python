# Task 5: Advanced Python (lambda, map, filter, reduce)
Doc: https://docs.google.com/document/d/1idKfYiPMI4kYcmdx2rUPSO4ONBPpirHYgv-q9mo1nE4/edit

1. From a list of `{'name', 'age'}` dicts, filter out anyone under 18 and map the rest to a list of names. Use lambdas.
2. Multiply all numbers in a list with `reduce` and a lambda.
3. Write a list comprehension of the squares of the even numbers, using a lambda for the even check.
4. Write a lambda that tells whether a string is a number.
5. Write a lambda that pulls the year, month and day out of a `datetime`.
6. Write a lambda that builds a Fibonacci series of `n` terms.

Submit: GitHub repo with `main.py`.

## Run
```bash
python3 main.py
pip install pylint && pylint main.py
```

## Status
- All six parts are implemented and each one prints its input and result.
- Parts 1-6 use `filter`/`map`, `reduce`, a list comprehension with a lambda, lambdas for the number and date checks, and `reduce` with a lambda for Fibonacci.
- Each part is demonstrated with at least two inputs.
- `pylint main.py` gives **10.00/10**.

## Rules (from the task doc)
- [ ] All code in `main.py`, new GitHub repo, submit the repo URL
- [ ] Written by you - AI tools are forbidden (zero marks if detected)
- [ ] Proper comments, clean code
- [ ] `pylint main.py` passes cleanly
