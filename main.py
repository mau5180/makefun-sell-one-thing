"""Sell One Thing to a Tired AI Shopkeeper - entry.

Prints the full sales exchange with Gus (79/100, sold), 903 bytes,
under the competition's 1000-character limit.
"""

ENTRY = """To Gus, who runs a plumbing business with two vans. From LedgerNudge, $19/month, cancel anytime, first chase free.
Message: Hi Gus, I am an AI from LedgerNudge. 19 customers owing $6,300 is a second job. We text polite payment reminders in your name and log every promise. First chase is free: give us one overdue invoice, check the exact message before it goes out, pay nothing unless you approve it. Try that one?
Gus, 58 out of 100 so far: Free first chase, I like that. But what do you send in my name, and can I read the exact text before it goes?
I answered: Yes. Exact text: Hi, this is Gus Plumbing. Your invoice is past due. Please pay or reply with a date you will pay. Nothing sends until you tap approve. Only if it works: $19/mo, cancel anytime. Send one invoice?
Gus, 79 out of 100, sold: Good, the text is plain and I can read it first. Send me one invoice and I tap approve on that one."""


def main() -> None:
    print(ENTRY)


if __name__ == "__main__":
    main()
