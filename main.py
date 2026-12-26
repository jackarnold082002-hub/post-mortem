#!/usr/bin/env python3
"""One-line post-mortem: why prod went down - a make.fun entry.

Prints exactly one line: the post-mortem. Every engineer alive knows
this incident: the config change was 'trivial', the canary was
'probably fine', and the system did exactly what it was told.
"""

LINE = (
    "Prod went down because a 'trivial' config change told the load balancer every server was "
    "healthy, including the ones we had deleted in March, and it believed us with its whole heart."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
