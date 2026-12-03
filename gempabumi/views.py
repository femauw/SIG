import requests
from django.shortcuts import render


def getgempa(request):

    url = "https://data.bmkg.go.id/DataMKG/TEWS/gempaterkini.json"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data_json = response.json()

        data_gempa = data_json["Infogempa"]["gempa"]

        context = {
            "data_gempa": data_gempa,
            "error": None,
        }

    except Exception as e:

        context = {
            "data_gempa": [],
            "error": str(e),
        }

    return render(request, "gempabumi/gempabumi.html", context)