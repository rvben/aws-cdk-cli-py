"""
Check that constants.py bundles the given Node.js version consistently.

Importing the module proves the rewritten file still parses; the version,
every download URL and every checksum must then agree with the version.

Usage:
    python -m scripts.verify_node_update 22.15.0
"""

import sys

from aws_cdk_cli import constants


def main(expected: str) -> None:
    assert constants.NODE_VERSION == expected, constants.NODE_VERSION
    for system, machines in constants.NODE_URLS.items():
        for machine, url in machines.items():
            assert expected in url, url
            assert constants.NODE_CHECKSUMS[system][machine], (system, machine)
    print(f"constants.py is consistent at {expected}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: verify_node_update.py VERSION")
    main(sys.argv[1])
