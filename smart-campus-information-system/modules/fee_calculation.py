# ============================================================
#   Lab 5 — Student Fee Calculation using Functions
#   Concept: Functions with default parameters
# ============================================================

def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    """
    Calculate total fee for a student.
    hostel_fee and transportation_fee are optional (default = 0).
    """
    total_fee = tuition_fee + hostel_fee + transportation_fee
    return total_fee


def fee_breakdown(tuition_fee, hostel_fee=0, transportation_fee=0):
    """Return detailed fee breakdown as a dictionary."""
    total = calculate_fee(tuition_fee, hostel_fee, transportation_fee)
    breakdown = {
        "tuition_fee":       tuition_fee,
        "hostel_fee":        hostel_fee,
        "transportation_fee": transportation_fee,
        "total_fee":         total,
        "components": []
    }
    if tuition_fee > 0:
        breakdown["components"].append({
            "label": "Tuition", "amount": tuition_fee,
            "percent": round(tuition_fee / total * 100, 1)
        })
    if hostel_fee > 0:
        breakdown["components"].append({
            "label": "Hostel", "amount": hostel_fee,
            "percent": round(hostel_fee / total * 100, 1)
        })
    if transportation_fee > 0:
        breakdown["components"].append({
            "label": "Transport", "amount": transportation_fee,
            "percent": round(transportation_fee / total * 100, 1)
        })
    return breakdown