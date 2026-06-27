from django.shortcuts import render,redirect
from .models import Flight, Booking

# Create your views here.
def home(request):
    flights = Flight.objects.all()
    if request.method == "GET":
        # source = request.GET['source']
        # destination = request.GET['destination']
        source = request.GET.get('source')
        destination = request.GET.get('destination')
        if source and destination:
            flights = Flight.objects.filter(
            source__icontains = source,
            destination__icontains = destination
        )
    return render(request, 'home.html', {'flights':flights})

def bookNow(request,id):
    data = Flight.objects.get(id=id)
    if request.method == "POST":
            Booking.objects.create(
            user=request.user,
            flight=data,
            name=request.POST['name'],
            email=request.POST['email'],
            phone=request.POST['phone'],
            aadhar=request.POST['aadhar'],
            age=request.POST['age'],
            seat_class=request.POST['seat_class'],
            seat_number=request.POST['seat_number']
            )
            return redirect('booking')
    
    return render(request, 'bookNow.html',{'data':data})

def booking(request):
    data = Booking.objects.filter(
        user = request.user
    )
    return render(request, 'booking.html', {'data':data})

def updateDetail(request,id):
    data = Booking.objects.get(id=id)
    if request.method == "POST":
        data.name = request.POST['name']
        data.email = request.POST['email']
        data.phone = request.POST['phone']
        data.aadhar = request.POST['aadhar']
        data.age = request.POST['age']
        data.seat_class = request.POST['seat_class']
        data.seat_number = request.POST['seat_number']
        data.save()
        return redirect('booking')
    return render(request,'updatedetail.html',{'data':data})

def history(request):
    return render(request,'history.html')


def about(request):
    return render(request,'about.html')

def support(request):
    return render(request, 'support.html')