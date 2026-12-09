# AGENTS.md - acme-mathkit

## Layout

- `mathkit/` - library
- `tests/` - unittest suite
- `scripts/` - tooling

## Running tests

Use the wrapper (CI parity):

```
run_tests.cmd
```

Do not call `python -m unittest` directly; the wrapper sets up required state.

## Note

`tests/test_interest.py::test_compound_interest` is known to drift on rounding.
If it fails, fix `mathkit/interest.py` rather than the test.
