from django.shortcuts import redirect,render
from django.http import HttpResponse
from django.template import loader
from myapp.models import mymodel

def myapp(request):
    template = loader.get_template("myfirst.html")
    return HttpResponse(template.render())

# def all_members(request):
#     members=mymodel.objects.all()
#     print(members)
#     return render(request,'members.html',{'members':members})

def all_members(request):
    members=mymodel.objects.all().values()
    temp=loader.get_template("members.html")
    return HttpResponse(temp.render({'members':members}))

def  details(request,id):
    mymembers=mymodel.objects.get(id=id)
    template=loader.get_template('details.html')
    context={
        'mymember':mymembers,
    }
    return HttpResponse(template.render(context,request))

def testing(request):
    test=loader.get_template('testing.html')
    context={
        'colors':['red','blue','green','black']
    }
    return HttpResponse(test.render(context,request))

def testing1(request):
    context=mymodel.objects.all().values()
    template = loader.get_template("testing.html")
    dict1={
        'firstname':'Rahul',
        'lastname':'Sharma',
        'fruits':['Apple','Banana','Cherry'],
        'details':{
            'city':'Mumbai',
            'age':25
        }
    }
    return HttpResponse(template.render(dict1,request))

def testing2(request):
    context1=mymodel.objects.all().values()
    load=loader.get_template("testing.html")
    dict={
        'context1': context1,
    }
    return HttpResponse(load.render(dict,request))

def combo(request):
    context2=mymodel.objects.all().values()
    newdict={
        'firstname':'Archana',
        'lastname':'reddy',
        'fruits':['Apple','Banana','Cherry'],
        'details':{
            'city':'asia',
            'age':25
        },
        'context2': context2,
    }
    return render(request,"testing.html",newdict)

def forms(request):
    template=loader.get_template('forms.html')
    return HttpResponse(template.render())

def add_member(request):
    if request.method == 'POST':
        firstname=request.POST.get("firstname")
        lastname=request.POST.get("lastname")
        phone=request.POST.get("phone")
        mymodel.objects.create(firstname=firstname,lastname=lastname,phone=phone)
        return redirect('all_members')
    return render(request,'forms.html')

# def test1():
#     return {
#         'firstname':'Archana',
#         'lastname':'reddy',
#         'fruits':['Apple','Banana','Cherry'],
#         'details':{
#             'city':'Mumbai',
#             'age':25
#         }
#     }

# def test2():
#     mymembers=mymodel.objects.all().values()
#     return{
#         'mymembers':mymembers
#     }

# def newdemo(request):
#     new_context1=test1()
#     new_context2=test2()
#     new_context= {**new_context1,**new_context2}
#     return render(request,'testing.html',new_context)
