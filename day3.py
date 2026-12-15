# Day 3 - Simple Spam Message Classification Demo

def rule_based_check(message):
    spam_words = ["free", "win", "prize"]
    words = message.lower().split()

    for word in spam_words:
        if word in words:
            return "spam"
    return "ok"


def learned_check(message):
    # A small example of a learned-style word matching classifier
    spam_words = ["click", "claim", "cash"]
    words = message.lower().split()

    for word in spam_words:
        if word in words:
            return "spam"
    return "ok"


messages = [
    "free lab session today after class",
    "click now to claim cash",
    "notes for room 204"
]

for message in messages:
    rule_result = rule_based_check(message)
    learned_result = learned_check(message)
    print(f"{message} | rule: {rule_result} | learned: {learned_result}")
