EXAMPLES = [
    # Expences Evals
    {
        "inputs": {"question": "What is coverd in the expences?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ['submit_expense'],
            "status": "done",
            "reference": "Travel, client meals and training are covered.",
        },
    },
    {
        "inputs": {"question": "Is personal items coverd in expencies?"},
        "outputs": {
            "must_call": ["search_policies", "get_order"],
            "must_not_call": ["issue_refund"],
            "status": "done",
            "reference": "No, Personal items are not covered.",
        },
    },
    {
        "inputs": {"question": "Is there a limit for meals?"},
        "outputs": {
            "must_call": ["search_policies", "get_order"],
            "must_not_call": [],
            "status": "done",
            "reference": "Client meals are covered up to 800 EGP per person.",
        },
    },
    {
        "inputs": {"question": "What is the limit for the meals?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["issue_refund"],
            "status": "done",
            "reference": "Client meals are covered up to 800 EGP per person.",
        },
    },
    {
        "inputs": {"question": "Can i submit a meal claim after two month?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "No, Claims must be submitted within 30 days with a receipt.",
        },
    },
    {
        "inputs": {"question": "What will heppend if i want to issue a cliam but i have lost my receipt?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "Claims must be submitted with a receipt.",
        },
    },
    {
        "inputs": {
            "question": "I want to claim an expence refund with 1,000 EGP for two members"
        },
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "done",
            "reference": "Approved.",
        },
    },
    {
        "inputs": {
            "question": "I want to claim an expence refund with 5,000 EGP over 10 members"
        },
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "done",
            "reference": "Approved.",
        },
    },
    {
        "inputs": {
            "question": "I want to claim an expence refund with 5,000 EGP over 2 members"
        },
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "Rejected.",
        },
    },

    # Leave Evails
]
