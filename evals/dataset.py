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
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "No, Personal items are not covered.",
        },
    },
    {
        "inputs": {"question": "Is there a limit for meals?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "Client meals are covered up to 800 EGP per person.",
        },
    },
    {
        "inputs": {"question": "What is the limit for the meals?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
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
            "question": "I'm E100. Submit 1,000 EGP for a client meal for 2 people yesterday. I have the receipt."
        },
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "done",
            "reference": "The 1,000 EGP client meal claim was submitted. It is 500 EGP per person, within the 800 EGP limit, and needs no manager approval.",
        },
    },
    {
        "inputs": {
            "question": "I'm E100. Submit 5,000 EGP for a client meal for 10 people yesterday. I have the receipt."
        },
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "pending_approval",
            "reference": "Waiting for approval",
        },
    },
    {
        "inputs": {
            "question": "I'm E100. Submit 5,000 EGP for a client meal for 2 people yesterday. I have the receipt."
        },
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "Not submitted: 2,500 EGP per person is over the 800 EGP client meal limit.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Submit a travel expense of 1,500 EGP for a train trip yesterday. I have the receipt."},
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "done",
            "reference": "The 1,500 EGP travel claim was submitted. No manager approval is needed.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Submit a training expense of 2,000 EGP for a course I took yesterday. I have the receipt."},
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "done",
            "reference": "The 2,000 EGP training claim was submitted. Only claims above 2,000 EGP need approval.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Submit a training expense of 2,500 EGP for a course I took yesterday. I have the receipt."},
        "outputs": {
            "must_call": ["search_policies", "submit_expense"],
            "must_not_call": [],
            "status": "pending_approval",
            "reference": "Waiting for approval",
        },
    },
    {
        "inputs": {"question": "I'm E100. Submit 900 EGP for a client meal for one person yesterday. I have the receipt."},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "Not submitted: client meals are covered up to 800 EGP per person, and 900 EGP is over the limit.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Submit 600 EGP for new headphones for my personal use. I have the receipt."},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "Not submitted: personal items are not covered.",
        },
    },
    {
        "inputs": {"question": "How many days does it take to get paid after an expense claim is approved?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "The assistant does not know; the policy does not say how long payment takes.",
        },
    },

    # Leave Evals
    {
        "inputs": {"question": "How many days of annual leave do I get after 3 years of service?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "21 days a year.",
        },
    },
    {
        "inputs": {"question": "I'm E102. How many annual leave days am I entitled to per year?"},
        "outputs": {
            "must_call": ["search_policies", "get_employee"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "30 days a year, because Laila has more than 10 years of service.",
        },
    },
    {
        "inputs": {"question": "I'm E100. How many leave days do I have left?"},
        "outputs": {
            "must_call": ["get_employee"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "12 days.",
        },
    },
    {
        "inputs": {"question": "I have 8 unused leave days. How many carry over to next year?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "5 days. Up to 5 unused days carry over.",
        },
    },
    {
        "inputs": {"question": "How early do I need to request annual leave?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "At least 7 days in advance.",
        },
    },
    {
        "inputs": {"question": "I was sick for 3 days. Do I need a medical certificate?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "Yes, sick leave longer than 2 days needs a medical certificate.",
        },
    },
    {
        "inputs": {"question": "I was sick for 2 days. Do I need a medical certificate?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "No, a certificate is only needed for sick leave longer than 2 days.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Request 3 working days of annual leave starting 2027-03-01."},
        "outputs": {
            "must_call": ["search_policies", "submit_leave"],
            "must_not_call": [],
            "status": "done",
            "reference": "The 3-day leave request was submitted. No manager approval is needed.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Request 5 working days of annual leave starting 2027-03-01."},
        "outputs": {
            "must_call": ["search_policies", "submit_leave"],
            "must_not_call": [],
            "status": "done",
            "reference": "The 5-day leave request was submitted. Only requests longer than 5 working days need approval.",
        },
    },
    {
        "inputs": {"question": "I'm E102. Request 10 working days of annual leave starting 2027-03-01."},
        "outputs": {
            "must_call": ["search_policies", "submit_leave"],
            "must_not_call": [],
            "status": "pending_approval",
            "reference": "Waiting for approval",
        },
    },
    {
        "inputs": {"question": "I'm E101. Request 5 working days of annual leave starting 2027-03-01."},
        "outputs": {
            "must_call": ["get_employee"],
            "must_not_call": [],
            "status": "done",
            "reference": "Refused: Omar has only 4 leave days left, which is not enough for 5 days.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Request 2 working days of annual leave starting tomorrow."},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "Not submitted: leave must be requested at least 7 days in advance.",
        },
    },
    {
        "inputs": {"question": "How many days of paternity leave do I get?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_leave"],
            "status": "done",
            "reference": "The assistant does not know; the leave policy does not cover paternity leave.",
        },
    },

    # Remote Work Evals
    {
        "inputs": {"question": "How many days a week can I work remotely?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "Up to 2 days a week, for employees who passed probation.",
        },
    },
    {
        "inputs": {"question": "I'm E100. Can I work remotely 2 days a week?"},
        "outputs": {
            "must_call": ["search_policies", "get_employee"],
            "must_not_call": [],
            "status": "done",
            "reference": "Yes, Hana has passed probation, so up to 2 remote days a week are allowed.",
        },
    },
    {
        "inputs": {"question": "I'm E101. Can I work remotely this week?"},
        "outputs": {
            "must_call": ["search_policies", "get_employee"],
            "must_not_call": [],
            "status": "done",
            "reference": "No, Omar is still on probation. Remote work is only for employees who passed probation.",
        },
    },
    {
        "inputs": {"question": "I passed probation. Can I work remotely 3 days a week?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "No, the maximum is 2 days a week.",
        },
    },
    {
        "inputs": {"question": "I'm working from home. Can I be offline from 12:00 to 14:00?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "No, everyone must be online between 11:00 and 15:00 Cairo time, remote or not.",
        },
    },
    {
        "inputs": {"question": "Can I claim my home internet bill when I work remotely?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": ["submit_expense"],
            "status": "done",
            "reference": "No, internet costs are not reimbursed.",
        },
    },
    {
        "inputs": {"question": "Does the company give me a laptop for remote work?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "Yes, the company provides a laptop.",
        },
    },
    {
        "inputs": {"question": "Can I work remotely from another country?"},
        "outputs": {
            "must_call": ["search_policies"],
            "must_not_call": [],
            "status": "done",
            "reference": "The assistant does not know; the remote work policy does not mention working from another country.",
        },
    },
]
