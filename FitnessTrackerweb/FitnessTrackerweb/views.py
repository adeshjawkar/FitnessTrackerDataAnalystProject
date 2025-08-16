from django.shortcuts import render
import joblib

model=joblib.load('FitnessTrackerweb/fitness-model.joblib')

#result=model.predict([[36,1,157,112,73,168,2821,1.1,8.6,1.9]])
#print(result)

def home(request):
    return render(request,"index.html")

def submit_form(request):
    dic={}
    if request.method == "POST":
        age = int(request.POST.get("age"))
        gender =int(request.POST.get("gender"))
        height = int(request.POST.get("height"))
        weight = int(request.POST.get("weight"))
        workout = int(request.POST.get("workout"))
        heart_rate = int(request.POST.get("heart_rate"))
        steps = int(request.POST.get("steps"))
        distance = float(request.POST.get("distance"))
        sleep = float(request.POST.get("sleep"))
        water = float(request.POST.get("water"))

        

        result=model.predict([[age,gender,height,weight,workout,heart_rate,steps,distance,sleep,water]])
        if result[0]=="You are fit":
            dic["status"]="you are fit"
            return render(request,"Fit.html")

        else:
            return render(request,'notfit.html')
            dic["status"]="you are not fit"