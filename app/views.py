
from django.shortcuts import render


def calculator(request):
    result = None
    error = None

    num1_value = ""
    num2_value = ""
    operation = "add"

    if request.method == "POST":
        num1_value = request.POST.get("num1", "").strip()
        num2_value = request.POST.get("num2", "").strip()
        operation = request.POST.get("operation", "add")

        # Validate empty inputs
        if not num1_value or not num2_value:
            error = "Please enter both numbers."

        else:
            try:
                num1 = int(num1_value)
                num2 = int(num2_value)

                if operation == "add":
                    result = num1 + num2

                elif operation == "subtract":
                    result = num1 - num2

                elif operation == "multiply":
                    result = num1 * num2

                elif operation == "divide":
                    if num2 == 0:
                        error = "Cannot divide by zero."
                    else:
                        result = num1 / num2

                elif operation == "floorDivision":
                    if num2 == 0:
                        error = "Cannot divide by zero."
                    else:
                        result = num1 // num2

                else:
                    error = "Please select a valid operation."

            except ValueError:
                error = "Invalid input. Please enter valid integers."

    context = {
        "result": result,
        "error": error,
        "num1_value": num1_value,
        "num2_value": num2_value,
        "operation": operation,
    }

    return render(request, "calculator.html", context)
