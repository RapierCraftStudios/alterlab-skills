#!/usr/bin/env python3
"""AlterLab research helper (stdlib only). Reads the API key from $ALTERLAB_API_KEY."""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Research question")
    parser.add_argument("--max-cost-microcents", default=500000, help="Platform spend cap in microcents")
    args = parser.parse_args()
    api_key = os.environ.get("ALTERLAB_API_KEY")
    if not api_key:
        print("Set ALTERLAB_API_KEY (create a key at https://alterlab.io/dashboard)", file=sys.stderr)
        return 2
    request = urllib.request.Request(
        "https://api.alterlab.io/api/v1/research",
        data=json.dumps({"query": args.query, "max_cost_microcents": int(args.max_cost_microcents)}).encode(),
        headers={"X-API-Key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            print(json.dumps(json.loads(response.read()), indent=2))
    except urllib.error.HTTPError as error:
        # Print the API's JSON reason (code, message, next step) instead of a traceback.
        print(error.read().decode(errors="replace"), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
