#!/usr/bin/env python3
"""
deterministic_vs_probabilistic.py
Deterministic and Probabilistic Behavior

CONCEPT: Traditional software is deterministic — same input, same output.
AI systems are probabilistic — same input can produce different outputs.
This demo makes that difference visible and introduces temperature.

REQUIREMENTS: Python 3.10+ | No external libraries
RUN: python deterministic_vs_probabilistic.py
"""
import hashlib, random, time, sys

GREEN="\033[92m"; CYAN="\033[96m"; YELLOW="\033[93m"; RED="\033[91m"
BOLD="\033[1m"; RESET="\033[0m"

SEP="─"*68

def sep(c="─"): print(CYAN+c*68+RESET)

# ── Deterministic: SHA-256 hash ───────────────────────────────────────────
def deterministic_hash(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]

# ── Probabilistic: simulated LLM token sampling ──────────────────────────
RESPONSES = {
    "classify this threat": [
        "This appears to be a phishing attempt targeting credential harvesting.",
        "Likely a social engineering attack. Recommend user awareness training.",
        "Credential phishing detected. Severity: HIGH. Block sender domain.",
        "Suspicious communication pattern consistent with BEC attack vectors.",
        "This threat matches known phishing templates. Confidence: 87%.",
    ]
}

def probabilistic_model(prompt, temperature=0.7):
    """Simulates token sampling with temperature control."""
    time.sleep(0.3)
    responses = RESPONSES.get(prompt.lower(), [
        "Unable to classify with high confidence.",
        "Pattern analysis inconclusive — recommend human review.",
        "Threat indicators present but context insufficient for classification.",
    ])
    # Temperature affects how uniform the sampling distribution is
    # Low temp → pick top response; high temp → sample more randomly
    if temperature < 0.3:
        return responses[0]
    elif temperature < 0.7:
        return random.choice(responses[:3])
    else:
        return random.choice(responses)

def run():
    sep("═")
    print(f"{BOLD}{CYAN}  Deterministic vs Probabilistic Demo{RESET}")
    print(f"  Illustrating why AI security differs from traditional software security")
    sep("═")

    prompt = "classify this threat"
    print(f"\n  {BOLD}Test input:{RESET} \"{prompt}\"\n")

    # ── Part 1: Deterministic ─────────────────────────────────────────────
    sep()
    print(f"  {BOLD}PART 1: Deterministic Function (SHA-256 Hash){RESET}")
    sep()
    print(f"  Same input → identical output every single time.\n")
    for i in range(4):
        result = deterministic_hash(prompt)
        print(f"  Run {i+1}: {GREEN}{result}{RESET}")
        time.sleep(0.2)
    print(f"\n  {BOLD}Security implication:{RESET} Behavior is {GREEN}fully predictable{RESET}.")
    print(f"  You can unit-test, audit, and prove safe behavior.\n")

    # ── Part 2: Probabilistic ─────────────────────────────────────────────
    sep()
    print(f"  {BOLD}PART 2: Probabilistic AI Model (temperature = 0.9){RESET}")
    sep()
    print(f"  Same input → {YELLOW}different output each run{RESET} due to sampling.\n")
    for i in range(4):
        result = probabilistic_model(prompt, temperature=0.9)
        print(f"  Run {i+1}: {YELLOW}{result}{RESET}")
    print(f"\n  {BOLD}Security implication:{RESET} Behavior is {YELLOW}not fully predictable{RESET}.")
    print(f"  You cannot test your way to a complete security guarantee.\n")

    # ── Part 3: Temperature effect ────────────────────────────────────────
    sep()
    print(f"  {BOLD}PART 3: Temperature Effect on Output Variance{RESET}")
    sep()
    print(f"  Temperature controls randomness. Low = consistent. High = variable.\n")
    for temp in [0.1, 0.5, 0.9]:
        results = set(probabilistic_model(prompt, temp) for _ in range(5))
        variance = len(results)
        bar = "█" * variance + "░" * (5 - variance)
        color = GREEN if variance == 1 else YELLOW if variance <= 3 else RED
        print(f"  Temperature {temp}: {color}[{bar}]{RESET} {variance}/5 unique outputs")
    print(f"\n  {BOLD}Security note:{RESET} High temperature = higher output variance = harder to audit.")
    print(f"  Production security tools often use low temperature for consistency.\n")

    # ── Key concepts ─────────────────────────────────────────────────
    sep("═")
    print(f"\n  {BOLD}KEY CONCEPTS from this demo:{RESET}\n")
    concepts = [
        ("Deterministic",  "Same input → same output. Traditional software. Fully testable."),
        ("Probabilistic",  "Same input → variable output. AI systems. Requires continuous monitoring."),
        ("Temperature",    "Controls output randomness. Security-relevant deployment parameter."),
        ("Inference",      "The act of using a trained model — where this demo's outputs come from."),
        ("Opacity",        "You cannot read model weights to prove behavior — design controls accordingly."),
    ]
    for term, definition in concepts:
        print(f"  {BOLD}{CYAN}{term:<18}{RESET} {definition}")

    print()
    sep("═")
    print(f"\n  {BOLD}{CYAN}TRY IT:{RESET}")
    print(f"  Change the temperature argument in probabilistic_model() calls above.")
    print(f"  Observe how output consistency changes — and think about what that means")
    print(f"  for auditing an AI-based security tool in production.")
    print()
    sep("═")

if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\n\n  Demo interrupted.")
        sys.exit(0)
