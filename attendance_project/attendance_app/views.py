from django.shortcuts import render,redirect
from .models import StudentAttendance
from .forms import StudentForm
import datetime


def indexpage(request):
    student_records= StudentAttendance.objects.all()
    context ={
         'student_records':student_records
    }
    return render(request, 'index.html',context)

def detailpage(request, record_id):
    selected = StudentAttendance.objects.get(id=record_id)
    context ={
         'selected':selected
    }
    return render(request, 'detail.html', context)

def formpage(request):
    if request.method == 'POST':
        form_data = request.POST
        sent_name = form_data.get('name')
        sent_student_id = form_data.get('student_id')
        sent_is_present ='is_present' in form_data
        sent_date = form_data.get('date')
 
        new_record = StudentAttendance()
        new_record.name = sent_name
        new_record.student_id = sent_student_id
        new_record.is_present= sent_is_present
        new_record.date= sent_date
        new_record.save()
        
        return redirect('/')
    return render(request, 'form.html')


def updatepage(request):
    if request.method == "POST":
        update_name = request.POST.get("name")
        update_student_id = request.POST.get("student_id")
        update_date = request.POST.get("date")
        update_is_present = request.POST.get("is_present")

        new_update = StudentAttendance()
        new_update.name = update_name
        new_update.student_id = update_student_id
        new_update.date = update_date
        new_update.is_present = update_is_present
        new_update.save()
        return redirect("detailpage")
    return render(request, "edit.html")


def deletepage(request,record_id):
    student_records =StudentAttendance.objects.get(id=record_id)
    if request.method == 'POST':
        student_records.delete()
        return redirect('/')
    context = {
     "student_records":student_records
}
    return render(request, 'delete.html',context)

def editpage(request, record_id):
    student = StudentAttendance.objects.get(pk=record_id)

    if request.method == "POST":
        student.name = request.POST.get('name')
        student.student_id = request.POST.get('student_id')

        date_str = request.POST.get('date')
        if date_str:
            try:
                student.date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            except ValueError:
                # handle invalid date input, for example:
                # you might want to add an error message here
                student.date = None
        else:
            student.date = None

        student.is_present = 'is_present' in request.POST

        student.save()
        return redirect('/')

    context = {
        'student': student
    }
    return render(request, 'edit.html', context)
