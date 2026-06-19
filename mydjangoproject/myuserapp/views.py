from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.core.mail import send_mail 
from django.conf import settings
from . models import student

def homepageview(request):
    return render(request,'home.html')

def aboutpageview(request):
    return render(request,'about.html')

def shoppageview(request):
    return render(request,'shop.html')

def contactpageview(request):
    return render(request,'contact.html')

def savesessiondata(request):
    request.session.set_expiry(10)
    request.session['username'] = ' Hello '
    return HttpResponse('Response created')

def getsessiondata(request):
  if request.session.has_key('username'):  
    msg = request.session['username']
    return HttpResponse(msg)
  else:
    return HttpResponse('session not presented')

def deletesession(request):
    del request.session['username']
    return HttpResponse('Deleted response')

def result(request):
  if request.method=='POST':  
    a=int(request.POST['num1'])
    b=int(request.POST['num2'])
    c=int(request.POST['num3'])
    d=a+b+c
    e=(a+b+c)/3
    f=''
    
    if e>80:
        f='A garde'
    elif   e<80 and e>60:
        f='B grade' 
    elif   e<60 and e>40:
        f='c grade'     
    else:
        f='d grade' 
               
           
    msg='A value is ',a,'   B value is ',b,'   sum is ',c
    return render(request,'ans.html',{'mya':a,'myb':b,'myc':c,'myd':d,'mye':e,'myf':f})
  return render(request,'result.html')

def contactprocess(request):
    a=int(request.POST['txt1'])
    b=int(request.POST['txt2'])
    c=int(request.POST['txt3'])
    d=a+b+c
    e=(a+b+c)/3
    f=''
    
    if e>80:
        f='A garde'
    elif   e<80 and e>60:
        f='B grade' 
    elif   e<60 and e>40:
        f='c grade'     
    else:
        f='d grade' 
               
           
    msg='A value is ',a,'   B value is ',b,'   sum is ',c
    return render(request,'ans.html',{'mya':a,'myb':b,'myc':c,'myd':d,'mye':e,'myf':f})

def loginpage(request):
    return render(request,'login.html')

def loginprocess(request):
    txt1 = request.POST['email']
    request.session['myemail'] = txt1
    return redirect(dashboard)

def dashboard(request):
    if request.session.has_key('myemail'):
        return render(request,'dashboard.html')
    else:
        return redirect(loginpage)
    
def logout(request):
    del request.session['myemail']
    return redirect(loginpage)    

def mailsenddemo(request): 
    subject = 'Django Mail Demo' 
    message = ' Hello How are you ?' 
    email_from = settings.EMAIL_HOST_USER 
    recipient_list = ['v',] 
    send_mail( subject, message, email_from, recipient_list )
    return HttpResponse("Mail Sent")

def contactpageview(request): 
    return render(request, 'contact2.html')

def mailsendprocess(request): 
    subject = request.POST['txt2'] 
    message = request.POST['txt3']
    recipient_list = [request.POST['txt1'],] 
    email_from = settings.EMAIL_HOST_USER 
    send_mail( subject, message, email_from, recipient_list ) 
    return HttpResponse("Mail Sent")

def addstudent(request):
    return render(request,'add-student.html')

def addstudentprocess(request):
    txt1 = request.POST['txt1']
    txt2 = request.POST['txt2']
    txt3 = request.POST['txt3']
    txt4 = request.POST['txt4']
    student.objects.create(name=txt1,mobile=txt2,email=txt3,address=txt4)
    send_mail(
        "Form Submitted",
        "Thank you for filling the form.",
        settings.EMAIL_HOST_USER,
        [txt3]
    )

    send_mail(
    "New Student Added",
    "Name: " + txt1 +
    "\nMobile: " + txt2 +
    "\nEmail: " + txt3 +
    "\nAddress: " + txt4,
    settings.EMAIL_HOST_USER,
    ["@gmail.com"]
)
   
    return HttpResponse("Thank you for submitting form")

def display(request):
    mystudentlist = student.objects.all()
    return render(request,'display-student.html',{'mydata':mystudentlist})            
                  
def delete_student(request, id):
    student.objects.get(id=id).delete()
    return redirect('display')               
                  
                  
            
    