# ============================================================
# DecodeLabs Logic Engine v1.0
# Project 1: Rule-Based AI Chatbot
# Author: Louay — ENSTAB, Tunisia
# ============================================================
#
# ARCHITECTURE: IPO Model (Input → Process → Output)
# ┌─────────────────────────────────────────────┐
# │  LAYER 1: Input Loop   — while True         │
# │  LAYER 2: Sanitization — .lower().strip()   │
# │  LAYER 3: Exit Gate    — break on "exit"    │
# │  LAYER 4: Knowledge    — O(1) + O(k) lookup │
# │  LAYER 5: Output       — print response     │
# └─────────────────────────────────────────────┘


# ----- LAYER 4: THE KNOWLEDGE BASE -----
# Defined as a module-level constant (ALL_CAPS convention).
# Built ONCE when the script loads, lives in memory permanently.
# O(1) hash map — lookup time is constant regardless of size.

RESPONSES = {
    # --- Greetings ---
    "hello":        "Hi there! Welcome to the DecodeLabs Logic Engine.",
    "hi":           "Hello! How can I assist you today?",
    "hey":          "Hey! What can I do for you?",
    "good morning": "Good morning! Ready to build something great today?",
    "good evening": "Good evening! How can I help you tonight?",

    # --- Farewells ---
    "bye":          "Goodbye! Keep engineering great things.",
    "goodbye":      "See you next time! Happy coding.",
    "see you":      "See you later! Don't forget to commit your code.",

    # --- About the Bot ---
    "what is your name":  "I am the DecodeLabs Logic Engine v1.0 — a rule-based AI chatbot.",
    "who made you":       "I was built by Louay, an engineering student at ENSTAB, Tunisia.",
    "what can you do":    "I can answer questions about AI, engineering, and DecodeLabs. Try 'what is ai' or 'what is machine learning'.",
    "how old are you":    "I was created in 2025 as part of the DecodeLabs Industrial Training Kit.",

    # --- AI & Technical ---
    "what is ai":               "Artificial Intelligence is the science of building systems that perform tasks normally requiring human intelligence — like reasoning, learning, and decision-making.",
    "what is machine learning":  "Machine Learning is a subset of AI where systems learn patterns from data instead of being explicitly programmed with rules.",
    "what is deep learning":     "Deep Learning is a branch of Machine Learning using multi-layered neural networks to model complex patterns in large datasets.",
    "what is a neural network":  "A Neural Network is a computing architecture inspired by the human brain — layers of interconnected nodes that process and transform data.",

    # --- DecodeLabs ---
    "what is decodelabs":         "DecodeLabs is an industrial training program that teaches AI engineering through hands-on, project-based learning.",
    "tell me about the training": "The DecodeLabs Training Kit covers rule-based systems, data pipelines, ML fundamentals, and hybrid AI architectures — all built from scratch.",

    # --- Conversational ---
    "tell me a joke":  "Why do programmers prefer dark mode? Because light attracts bugs.",
    "thank you":       "You're welcome! Anything else I can help with?",
    "thanks":          "No problem! Let me know if you need anything else.",
    "how are you":     "I am functioning within normal parameters. How are you?",
    "help":            "I can help with topics like AI, machine learning, and DecodeLabs. Type 'what can you do' for a full list.",
}

# KEYWORDS dictionary — secondary fallback layer.
# Priority rule: more specific keywords must come BEFORE general ones.
# Reason: keyword_search() returns the FIRST match it finds.
# Example: "neural network" must appear before "neural" and "network"
# separately — otherwise "neural" would win for every neural-related input.
#
# Important: do NOT duplicate any key that already exists in RESPONSES.
# RESPONSES handles exact matches via O(1) lookup. Any key here that
# exactly matches a full user input is dead code — it can never be reached.

KEYWORDS = {
    # --- AI & Technical (specific before general) ---
    "neural network":  "Neural networks are systems inspired by the human brain. Ask 'what is a neural network' for the full breakdown.",
    "machine learning":"Machine Learning is where systems learn from data. Try asking 'what is machine learning' for details.",
    "deep learning":   "Deep Learning uses layered neural networks for complex tasks. Ask 'what is deep learning' to learn more.",
    "ai":              "AI (Artificial Intelligence) is the field of building intelligent systems. Try 'what is ai' for a full definition.",
    "learning":        "There are many types of learning in AI — machine learning, deep learning, reinforcement learning. Which interests you?",
    "neural":          "Neural networks are computing systems inspired by the human brain. Ask 'what is a neural network' to learn more.",
    "robot":           "Robotics combines AI, mechanical engineering, and electronics to build intelligent machines.",
    "python":          "Python is one of the most popular languages for AI and data science — and it's what this chatbot is built with!",

    # --- Bot Identity ---
    "name":     "I'm the DecodeLabs Logic Engine v1.0, built by Louay at ENSTAB.",
    "who":      "I was created by Louay, an engineering student at ENSTAB, Tunisia.",

    # --- DecodeLabs ---
    "decode":   "DecodeLabs is an industrial AI training program. Ask 'what is decodelabs' for the full overview.",
    "training": "The DecodeLabs Training Kit covers rule-based systems, data pipelines, and hybrid AI architectures.",

    # --- Conversational ---
    "joke":     "Here's one: Why do programmers prefer dark mode? Because light attracts bugs!",
    "thank":    "You're welcome! Happy to help anytime.",
}


# ----- LAYER 4a: KEYWORD SCANNER (Secondary Matching) -----
def keyword_search(clean_input):
    """
    Scans the sanitized input for any known keyword as a substring.

    Called ONLY when the Tier 1 exact match fails (cache miss).
    Loops through KEYWORDS in insertion order — more specific
    keywords must be defined first (see KEYWORDS priority note above).

    Complexity: O(k) where k = number of keywords.
    Acceptable because it only runs on Tier 1 misses.

    Args:
        clean_input (str): Pre-sanitized user input.

    Returns:
        str or None: Matched response, or None if no keyword found.
    """
    for keyword in KEYWORDS:
        if keyword in clean_input:
            return KEYWORDS[keyword]
    return None


# ----- LAYER 4b: TWO-TIER LOOKUP -----
def get_response(clean_input):
    """
    Two-tier matching system:
      Tier 1 — Exact match:   O(1) dictionary lookup in RESPONSES
      Tier 2 — Keyword scan:  O(k) substring search in KEYWORDS
      Tier 3 — Fallback:      default message, always fires

    FIX APPLIED: uses 'is not None' instead of truthiness check.
    Reason: if exact = "" (empty string), 'if exact' would evaluate
    to False and incorrectly fall through to Tier 2. 'is not None'
    checks only for key absence — the one condition we actually want.

    Args:
        clean_input (str): Pre-sanitized user input.

    Returns:
        str: The best available response.
    """
    # Tier 1: Exact match — O(1)
    exact = RESPONSES.get(clean_input)
    if exact is not None:
        return exact

    # Tier 2: Keyword scan — O(k), only runs on Tier 1 miss
    keyword_match = keyword_search(clean_input)
    if keyword_match is not None:
        return keyword_match

    # Tier 3: Default fallback — always fires, never fails
    return "I'm sorry, I don't understand that yet. Try 'help' to see what I can do."


# ----- LAYERS 1 + 2 + 3 + 5: THE MAIN CONTROL LOOP -----
def main():
    """
    The main control loop — the heartbeat of the chatbot.
    Implements the IPO Model: Input → Process → Output.
    Runs continuously like a PLC scan cycle until 'exit' is received.
    """

    # --- SYSTEM INITIALIZATION ---
    print("=" * 50)
    print("  DecodeLabs Logic Engine v1.0")
    print("  Type 'exit' to shut down.")
    print("=" * 50)
    print()

    # --- LAYER 1: THE INPUT LOOP ---
    while True:

        # INPUT — capture raw signal from the user
        user_input = input("You: ")

        # --- LAYER 2: SANITIZATION ---
        # Normalize BEFORE any logic runs.
        # .lower()  → "HELLO" and "hello" both match "hello"
        # .strip()  → "  hello  " matches "hello"
        clean_input = user_input.lower().strip()

        # --- LAYER 3: EXIT GATE ---
        # Placed AFTER sanitization so "EXIT", "Exit", "  exit  " all work.
        # Placed BEFORE lookup because exit is a control signal, not a query —
        # it must be intercepted with higher priority than normal processing,
        # just like an emergency stop on an industrial machine.
        if clean_input == "exit":
            print("\nShutting down. Goodbye, Louay. Keep engineering. 🔩")
            break

        # --- LAYER 5: PROCESS → OUTPUT ---
        response = get_response(clean_input)
        print(f"Bot: {response}\n")


# ----- THE IGNITION KEY -----
# Ensures main() only runs when this file is executed directly.
# If another script imports this file, this block is skipped —
# allowing RESPONSES and get_response() to be reused as a module.
if __name__ == "__main__":
    main()