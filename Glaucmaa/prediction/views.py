from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from django.contrib.auth.models import User
from .models import Patient
from tensorflow import keras
import tensorflow as tf
import numpy as np
import cv2
from django.contrib import messages
from .models import Patient
from django.core.paginator import Paginator
import sys
sys.getdefaultencoding()
'utf-8'


def predict_page(request):
    if request.method == "POST":
        return render(request, 'Genius.html')
    else:
        return render(request, 'Genius.html')


# Create your views here.
def prediction(request):
    if request.method == "POST":
        patient = Patient()
        patient.Doctor = request.user
        patient.name = request.POST.get('PN')
        patient.age = request.POST.get('PA')
        if len(request.FILES) != 0:
            patient.image = request.FILES['PI']
        
        model = keras.models.load_model('models/imageclassifier2.h5')
        fs = FileSystemStorage()
        filePathName = fs.save(patient.image.name, patient.image)
        filePathName = fs.url(filePathName)
        testimage = '.'+filePathName
        img = cv2.imread(testimage)
        resize = tf.image.resize(img, (256,256))
        yhat = model.predict(np.expand_dims(resize/255, 0))
        print(yhat)
        
        if yhat > 0.5: 
             messages.success(request,'Unfortunately: You suspicious to have glaucoma 🤕')
             patient.result = "Positive"
        else:
            messages.success(request,'Congratulations: You are safe 🥳')
            patient.result="Negative"
        patient.accurecy = yhat*100
        print(yhat)
        patient.save()    
        return redirect('prediction')
    else:
        return render(request, 'Genius.html', {})


def hist(request):
    user = request.user.id
    patient_list= Patient.objects.filter(Doctor_id=user)
    p = Paginator(patient_list, 10)
    page_list = request.GET.get('page')
    patients = p.get_page(page_list)
    nums = "Page" * patients.paginator.num_pages
    context = {
      'patients': patients,
      'nums':nums
    }
    return render(request, 'history.html', context)


def delete_rec(request, id):
    patient = Patient.objects.filter(id = id)
    patient.delete()
    messages.success(request, "Patient record removed successfully")
    return redirect('history')


def view_rec(request, id):
    patient = Patient.objects.filter(id=id)
    context = {'patient': patient}
    return render(request, 'card2.html', context)

