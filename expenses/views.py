from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    category_total = {}
    category_percentage = {}
    total = 0
    category_summary = []

    expenses = [
        {"title": "Lunch", "amount": 2500000, "category": "Food"},
        {"title": "Taxi", "amount": 150000, "category": "Transport"},
        {"title": "Book", "amount": 500000, "category": "Education"},
        {"title": "Book2", "amount": 54000, "category": "Education"},
        {"title": "Book3", "amount": 54000, "category": "Education"},
        {"title": "Book4", "amount": 54000, "category": "Education"},
        {"title": "Book5", "amount": 54000, "category": "Education"},
        {"title": "Book6", "amount": 54000, "category": "Education"},
        {"title": "Book7", "amount": 54000, "category": "Education"},
    ]
    for expense in expenses:
        if expense["category"] in category_total:
            category_total[expense["category"]] += expense["amount"]

        else:
            category_total[expense["category"]] = expense["amount"]
        total += expense["amount"]

    for category, value in category_total.items():
        category_percentage[category] = round((value / total) * 100, 2)

    for category, total in category_total.items():
        category_summary.append(
            {
                "category": category,
                "total": total,
                "percentage": category_percentage[category],
            }
        )

    context = {"expenses": expenses, "category_summary": category_summary}
    return render(request, "expenses/home.html", context)


def about(request):
    name = request.GET.get("name")

    if name and name.strip():
        return HttpResponse(f"hello {name}, Welcome to About page")
    else:
        return HttpResponse("Hello there, Welcome to About page")


def about_name(request, name, age):
    return HttpResponse(f"Hello {name}, next year you will be {age+1}")


def profile(request, name, age):
    profile_text = f"""
    Profile.
    Name: {name}
    Age: {age}
    Next Year: {age+1}
    """

    return HttpResponse(profile_text)


def profile_query(request):
    name = request.GET.get("name")
    age = request.GET.get("age")

    if name and name.strip():
        name_message = f"Hello {name}"
    else:
        name_message = "Hello there"

    if age:
        age_message = f"Age: {age}"
    else:
        age_message = "Age: Unknown"

    return HttpResponse(f"{name_message} - {age_message}")


def calculate_expense(request):
    amount = request.GET.get("amount")
    tax = request.GET.get("tax")

    if amount is None or tax is None:
        return HttpResponse("Error: amount and tax are required")

    try:
        amount = int(amount)
        tax = int(tax)
    except ValueError:
        return HttpResponse("Error: amount and tax must be numbers")

    tax_amount = amount * (tax / 100)
    total = amount + tax_amount

    return HttpResponse(
        f"Original Amount: {amount} -- Tax: {tax_amount} -- Total: {total}"
    )
