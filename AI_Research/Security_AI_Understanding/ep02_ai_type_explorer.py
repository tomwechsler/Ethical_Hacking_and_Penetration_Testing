#!/usr/bin/env python3
"""
ai_type_explorer.py
AI Types: Generative, ML, Statistical, Deep Learning

CONCEPT: Each AI type has a distinct mechanism, a distinct cybersecurity
application, and a distinct primary attack surface. This demo walks all
types and ends with a recall quiz.

REQUIREMENTS: Python 3.10+ | No external libraries
RUN: python ai_type_explorer.py
"""
import time, sys, random

GREEN="\033[92m"; CYAN="\033[96m"; YELLOW="\033[93m"
RED="\033[91m"; BOLD="\033[1m"; RESET="\033[0m"; MAGENTA="\033[95m"

def sep(c="─"): print(CYAN+c*68+RESET)

AI_TYPES = [
    {
        "name": "Statistical Learning",
        "mechanism": "Applies mathematical models (regression, Bayes, decision trees) to find patterns. No neural networks. Explicit feature engineering required.",
        "cyber_use": "Network baseline anomaly detection, log frequency analysis, spam scoring",
        "attack_surface": "Baseline data corruption — inject normal-looking malicious traffic during training window to shift the 'normal' baseline",
        "exam_attack": "Data poisoning at baseline level",
        "color": GREEN,
    },
    {
        "name": "Machine Learning",
        "mechanism": "Algorithms that improve through experience. Model adjusts weights based on labeled feedback. Includes random forests, SVMs, gradient boosting.",
        "cyber_use": "Malware classification, spam filtering, endpoint behavioral detection",
        "attack_surface": "Training pipeline — mislabeled samples, poisoned feedback loops, adversarial feature crafting",
        "exam_attack": "Label poisoning / training data manipulation",
        "color": CYAN,
    },
    {
        "name": "Deep Learning",
        "mechanism": "Multi-layer neural networks that learn hierarchical representations. Each layer abstracts higher-level features. Requires large datasets and compute.",
        "cyber_use": "Image-based threat detection, behavioral analytics, SIEM enrichment, speech recognition in fraud detection",
        "attack_surface": "Model inversion (reconstruct training data from queries), adversarial examples (crafted inputs that cause misclassification)",
        "exam_attack": "Adversarial examples / model inversion",
        "color": YELLOW,
    },
    {
        "name": "Generative AI",
        "mechanism": "Produces new content (text, images, code, audio) by learning the underlying distribution of training data. Includes LLMs, diffusion models, GANs.",
        "cyber_use": "Threat intel summarization, incident report drafting, code vulnerability review, security chatbots",
        "attack_surface": "Prompt injection, jailbreaking, data exfiltration through outputs, training data memorization",
        "exam_attack": "Prompt injection / jailbreaking",
        "color": MAGENTA,
    },
    {
        "name": "NLP / Large Language Models",
        "mechanism": "Transformer architecture processes tokenized text via attention mechanism. Predicts next tokens based on context window. Trained on internet-scale text.",
        "cyber_use": "Security assistant chatbots, alert triage, phishing analysis, policy Q&A systems",
        "attack_surface": "Context window — anything injected into context (direct or indirect) can influence output",
        "exam_attack": "Indirect prompt injection via documents/tools",
        "color": CYAN,
    },
    {
        "name": "Generative Adversarial Networks (GANs)",
        "mechanism": "Two networks compete: generator creates synthetic content, discriminator classifies real vs fake. Both improve until generator output is indistinguishable.",
        "cyber_use": "Synthetic training data generation (defensive), deepfake detection testing",
        "attack_surface": "Used offensively: deepfake media, adversarial examples for other classifiers, synthetic phishing content",
        "exam_attack": "Deepfakes / adversarial input generation",
        "color": RED,
    },
]

QUIZ_QUESTIONS = [
    {
        "q": "Which AI type is most vulnerable to adversarial examples designed to cause misclassification?",
        "options": ["A) Statistical Learning", "B) Deep Learning", "C) GANs", "D) Reinforcement Learning"],
        "answer": "B",
        "explain": "Deep learning classifiers are the primary target of adversarial examples — crafted inputs that exploit the model's learned decision boundaries."
    },
    {
        "q": "An attacker injects malicious network traffic during a model's training window, causing it to treat that traffic as normal. Which AI type and attack?",
        "options": ["A) Deep Learning — model inversion", "B) LLM — prompt injection",
                    "C) Statistical/ML — baseline/data poisoning", "D) GAN — discriminator bypass"],
        "answer": "C",
        "explain": "Baseline poisoning targets statistical and ML anomaly detectors. Normalizing malicious activity during training blinds the model to it in production."
    },
    {
        "q": "Which technology produces realistic deepfake video and synthetic adversarial images?",
        "options": ["A) Transformer LLMs", "B) Statistical classifiers",
                    "C) Generative Adversarial Networks", "D) Reinforcement learning agents"],
        "answer": "C",
        "explain": "GANs train a generator and discriminator in opposition, producing synthetic content indistinguishable from real — the basis of deepfake production."
    },
]

def run():
    sep("═")
    print(f"{BOLD}{CYAN}  AI Type Explorer{RESET}")
    print(f"  Mechanism · Cybersecurity Use · Attack Surface · Example Attack")
    sep("═")
    print()

    for i, t in enumerate(AI_TYPES):
        sep()
        print(f"{BOLD}{t['color']}  {i+1}. {t['name']}{RESET}")
        sep()
        print(f"  {BOLD}Mechanism    :{RESET} {t['mechanism']}")
        print()
        print(f"  {BOLD}Cyber use    :{RESET} {CYAN}{t['cyber_use']}{RESET}")
        print()
        print(f"  {BOLD}Attack surface:{RESET} {YELLOW}{t['attack_surface']}{RESET}")
        print()
        print(f"  {BOLD}Example attack:{RESET} {RED}{t['exam_attack']}{RESET}")
        print()
        time.sleep(0.4)

    sep("═")
    print(f"\n  {BOLD}{CYAN}RECALL QUIZ — 3 Questions{RESET}\n")
    score = 0
    for i, q in enumerate(QUIZ_QUESTIONS):
        sep()
        print(f"  Q{i+1}: {q['q']}\n")
        for opt in q['options']:
            print(f"    {opt}")
        print()
        ans = input(f"  Your answer (A/B/C/D): ").strip().upper()
        if ans == q['answer']:
            print(f"  {GREEN}✔ Correct!{RESET} {q['explain']}\n")
            score += 1
        else:
            print(f"  {RED}✘ Incorrect. Answer: {q['answer']}.{RESET} {q['explain']}\n")
        time.sleep(0.3)

    sep("═")
    color = GREEN if score == 3 else YELLOW if score >= 2 else RED
    print(f"\n  {BOLD}Quiz result: {color}{score}/3{RESET}")
    if score < 3:
        print(f"  Review the AI type(s) you missed above before moving on.")
    else:
        print(f"  {GREEN}All correct — well done!{RESET}")
    print()
    sep("═")

if __name__ == "__main__":
    try:
        run()
    except KeyboardInterrupt:
        print("\n\n  Demo interrupted.")
        sys.exit(0)
