"""Educational password brute-force demonstration utilities."""

import itertools
import time
from typing import Dict, Generator, Optional


def generate_candidates(charset: str, max_length: int) -> Generator[str, None, None]:
    """Generate candidate passwords up to a maximum length."""
    for length in range(1, max_length + 1):
        for candidate in itertools.product(charset, repeat=length):
            yield "".join(candidate)


def brute_force_password(
    target: str,
    charset: Optional[str] = None,
    max_length: int = 4,
    verbose: bool = False,
) -> Dict[str, object]:
    """Attempt to brute-force a target password using a fixed charset."""
    if charset is None:
        charset = "abcdefghijklmnopqrstuvwxyz0123456789"
    if len(target) > max_length:
        raise ValueError("Target password length must be less than or equal to max_length")

    start_time = time.time()
    attempts = 0
    for candidate in generate_candidates(charset, max_length):
        attempts += 1
        if verbose and attempts % 100000 == 0:
            print(f"[attempts={attempts}] guessing {candidate}")
        if candidate == target:
            elapsed = time.time() - start_time
            return {
                "target": target,
                "candidate": candidate,
                "attempts": attempts,
                "elapsed_seconds": elapsed,
            }

    raise RuntimeError("Password not found within the given max_length")
