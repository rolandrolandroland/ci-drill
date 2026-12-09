[![tests](https://github.com/rolandrolandroland/ci-drill/actions/workflows/tests.yml/badge.svg)](https://github.com/rolandrolandroland/ci-drill/actions/workflows/tests.yml)

# ci-drill

A ten-line package and three tests for practising continuous integration. You break the build three ways on purpose and read each log. `raingauge` sums a week of rainfall readings; the problem doesn't matter, only the CI does.

## Set up (once)

1. Make a local environment and check that the tests pass. Run this from this folder:

   ```bash
   /opt/homebrew/bin/python3.13 -m venv .venv
   source .venv/bin/activate
   python -m pip install -e '.[test]'
   python -m pytest
   ```

2. On github.com, create an empty public repository named `ci-drill`. Leave out the README, `.gitignore` and license, so your first push has nothing to merge with.
3. Push:

   ```bash
   git remote add origin git@github.com:rolandrolandroland/ci-drill.git
   git push -u origin main
   ```

4. Open the repository's **Actions** tab and click into the run, then the `test` job. Expand every step, including the setup and cleanup steps GitHub adds. Find the line that says whether the pip cache was hit.
5. Reload the repository's front page. The badge at the top of this README should be green.

## The drill

For each break, **predict before you push**:

- which step goes red;
- what pytest prints;
- the exit code.

Then push, read the log, and write the prediction and what you saw in your learning log. Run each break locally first, too, and notice when your Mac disagrees with CI.

### Break 1: a failing assertion

1. In `test_total_adds_every_day`, change `== 4.0` to `== 4.5`.
2. Commit and push.
3. Look for:
   - the red step;
   - pytest's explanation of the failed assertion;
   - the summary line;
   - `Process completed with exit code ...`.
4. Undo the change:

   ```bash
   git revert --no-edit HEAD && git push
   ```

### Break 2: a missing dependency

1. Delete `"numpy"` from `dependencies` in `pyproject.toml`.
2. Reinstall locally with `python -m pip install -e '.[test]'` and run `python -m pytest`. Explain why it still passes.
3. Commit and push.
4. Look for:
   - whether any test ran at all;
   - the exception;
   - the summary line and the exit code;
   - which cache key step 3 restored, and whether the post step saved a cache.
5. Undo with `git revert` as in Break 1.

### Break 3: a test that needs an uncommitted data file

1. Stop tracking the data file but keep it on disk, as if it had never been committed:

   ```bash
   echo 'tests/data/' >> .gitignore
   git rm --cached tests/data/station.csv
   git add .gitignore
   git commit -m "Stop tracking the station data"
   ```

2. Run the tests locally; they still pass. Push.
3. Look for the exception, the summary line and the exit code.
4. Fix it the way geom-mesh-net does: make the test skip when the file isn't there. Write it yourself. Hint: `pytest.mark.skipif` takes a condition and a `reason=`.
5. Push. The run goes green. Read the summary line: does the log say which test skipped, and why?
6. Change one thing: add `-rs` to the pytest command in `.github/workflows/tests.yml`, then push. Read the summary again.
7. Restore the file:
   - delete the line you added to `.gitignore`;
   - run `git add tests/data/station.csv`;
   - commit and push.

   You should get 3 passed. Decide: for a seven-line file, should the test skip or should the file be committed? What about geom-mesh-net's data directories?

### Optional: a matrix

Run the job on Python 3.12 and 3.13:

1. Add a `strategy: matrix:` block to the job.
2. Change `python-version` to read from it.

Count the jobs in the run and compare their cache keys. Then decide what the second version bought you.

## When you're done

The GitHub repository is throwaway. You can delete it under Settings → Danger Zone once step 0 is finished.
