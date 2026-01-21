from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Feedback

@csrf_exempt
def feedback_api(request):

    if request.method == "POST":
        data = json.loads(request.body)

        # ✅ If data is a list
        if isinstance(data, list):
            for item in data:
                Feedback.objects.create(
                    name=item.get("name"),
                    email=item.get("email"),
                    message=item.get("message")
                )
        else:
            Feedback.objects.create(
                name=data.get("name"),
                email=data.get("email"),
                message=data.get("message")
            )

        return JsonResponse({
            "status": "success",
            "message": "Feedback saved"
        })

    elif request.method == "GET":
        feedbacks = list(Feedback.objects.values())
        return JsonResponse(feedbacks, safe=False)

    return JsonResponse({"error": "Method not allowed"}, status=405)
