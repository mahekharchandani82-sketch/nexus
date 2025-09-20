from django.shortcuts import render

from mainapp.models import Contact

# Create your views here.
def index_page(request):
    if request.method == "POST":
        data = request.POST
        naturalid = data.get("naturalid")
        quantumid = data.get("quantumid")
        transmission = data.get("transmission")

        contact = Contact.objects.create(
            naturalid = naturalid,
            transmission = transmission,
            quantumid = quantumid,

        )
                

    return render(request,"index.html")

