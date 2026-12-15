# When can a canceled book order go to print?

A customer can cancel a book while it is queued for production. From that point the workflow permits one transition, to the content-deleted state. Once the content is deleted, every further transition is rejected.

This sample uses the order-state validator and cancellation tests from Book Foundry revision `f324c2c`. The checks run entirely in memory. They exercise the rules that allow or reject a state change. They do not send a print order or delete files.

## Run the example

From this directory with Python 3.12, run the following command. It needs only the standard library.

```sh
python3.12 -m unittest discover -s tests -p 'test_retention_boundaries.py' -v
```

The first test takes one queued order through cancellation and deletion. The next two try every possible destination from each of those states. All three tests should pass. To follow a decision, open [the tests](tests/test_retention_boundaries.py), then [the validator](book_foundry/state.py) and find `assert_transition`.
