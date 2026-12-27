"""The matcher must give the same answer in every process.

Many database rows normalize to the same text ("AXS TV", "AXS TV (SD FEED)"),
and the exact stage returns the first one it meets. get_candidates used to
return the order of a Python set, which changes with the process hash seed, so
one channel could be renamed differently on each run.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

PLUGIN_DIR = Path(__file__).resolve().parent.parent / "Channel-Maparr"

SCRIPT = """
import json, logging, sys
logging.disable(logging.CRITICAL)
sys.path.insert(0, sys.argv[1])
import fuzzy_matcher
names = json.loads(sys.argv[2])
queries = json.loads(sys.argv[3])
matcher = fuzzy_matcher.FuzzyMatcher(plugin_dir=sys.argv[1], match_threshold=80)
matcher.precompute_normalizations(names + queries, [])
matcher.build_token_index(names, [])
out = {}
for query in queries:
    candidates = matcher.get_candidates(query, [])
    out[query] = [candidates, matcher.fuzzy_match(query, candidates, [])[0]]
print(json.dumps(out))
"""

NAMES = [
    "AXS TV (SD FEED)", "AXS TV HD", "AXS TV",
    "Cinemax Action HD (Pacific)", "Cinemax Action HD", "Cinemax Action (Pacific)",
    "FYI (Pacific)", "FYI Channel HD",
    "BET GOSPEL", "BET Gospel", "BET GOSPEL SD",
]


def _run(seed, queries):
    env = dict(os.environ, PYTHONHASHSEED=str(seed))
    done = subprocess.run(
        [sys.executable, "-c", SCRIPT, str(PLUGIN_DIR), json.dumps(NAMES), json.dumps(queries)],
        env=env, capture_output=True, text=True, timeout=120)
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout.strip().splitlines()[-1])


def test_candidates_and_matches_do_not_depend_on_the_hash_seed():
    queries = ["AXS TV", "Cinemax Action", "FYI", "BET Gospel"]
    results = [_run(seed, queries) for seed in range(1, 6)]
    assert all(result == results[0] for result in results), results


@pytest.mark.parametrize("query, expected", [
    ("AXS TV", "AXS TV"),                     # the same spelling wins
    ("BET Gospel", "BET Gospel"),             # letter case included
    ("bet gospel sd", "BET GOSPEL SD"),       # then the same text in another case
    ("Cinemax Action", "Cinemax Action HD"),  # then no parenthesized qualifier
    ("FYI", "FYI Channel HD"),                # even when the qualified name is shorter
])
def test_a_tie_goes_to_the_closest_spelling(query, expected):
    assert _run(1, [query])[query][1] == expected
