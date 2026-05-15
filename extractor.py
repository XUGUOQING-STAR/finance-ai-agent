import re

def extract_invoice_info(text):

    amount_pattern = r"\d+\.\d{2}"

    amounts = re.findall(amount_pattern, text)

    return {
        "invoice_amount": amounts[0] if amounts else "0.00",
        "invoice_type": "增值税发票",
        "status": "success"
    }
