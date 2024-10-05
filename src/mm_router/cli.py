from __future__ import annotations

import argparse
import json

from .models import RequestSpec
from .policy import load_policy, route_request


def main() -> None:
    parser = argparse.ArgumentParser(description="Route multimodal requests to candidate models.")
    parser.add_argument("--policy", required=True, help="Path to YAML policy file")
    parser.add_argument("--request-json", required=True, help="JSON string with request fields")
    args = parser.parse_args()

    request_data = json.loads(args.request_json)
    request = RequestSpec.from_dict(request_data)
    policy = load_policy(args.policy)
    decision = route_request(policy, request)

    print(json.dumps(decision, indent=2))


if __name__ == "__main__":
    main()
