from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import usermodel
from .models import student 
from .models import product
from .models import employee



# Create your views here.
def demo(request):
    return HttpResponse("haiii")

def f(request):
    dict = {'fruits':'apple'}
    return render(request,"page.html",{'data':dict})

def fun2(request):
    item =[
        {'name':'apple','price':50},
         {'name':'mango','price':50},
          {'name':'cherry','price':50},


    ]
    return render(request,"page2.html",{'items':item})

# def fun2(request):
#     item = [
#         {'name':'apple','price':50},
#          {'name':'mango','price':50},
#           {'name':'cherry','price':50},
#     ]

#     item1 = [
#         {'name':'apple','price':50},
#          {'name':'mango','price':50},
#           {'name':'cherry','price':50},
#     ]

#     item2 = [
#         {'name':'apple','price':50},
#          {'name':'mango','price':50},
#           {'name':'cherry','price':50},
#     ]

#     context = {
#         'items': item,
#         'item1':item1,
#         'item2':item2
#     }

#     return render(request, "page2.html", context)


def context(request):
    context = {
        'items': [
            {
            'name': 'apple',
            'price': 50,
            'Quantity': 20,
            },
            {
            'name': 'banana',
            'price': 30,
            'Quantity': 15,
            } 
        ]
    }
    return render(request, "page2.html", context)

def product_list(request):
    products = [
        {
             'name': 'Laptop',
             'price':  999.99 ,
             'in_stock': True
        },
        {
            'name': 'Smartphone',
             'price':  599.99 ,
             'in_stock': False
        },
        {
            'name': 'Tablet',
             'price':  299.99 ,
             'in_stock': True
        },
                {
            'name': 'HeadPhones',
             'product price':  149.99 ,
             'in_stock': True
        }

 ]
    context = {
        'products': products
    }
    return render(request, 'product.html',context)

def reads(request):
    data=usermodel.objects.all()
    return render(request,"page3.html",{'data1':data})

def create(request):
    if request.method=="POST":
        name1=request.POST.get('name')
        age1=request.POST.get('age')
        place1=request.POST.get('place')
        usermodel.objects.create(username=name1,age=age1,place=place1)
        return redirect('read1')
    return render(request,"create.html")

def update(request,id):
    user=usermodel.objects.get(id=id)
    if request.method=='POST':
        name1=request.POST['name']
        age1=request.POST['age']
        place1=request.POST['place']
        user.username = name1
        user.age = age1
        user.place = place1
        user.save()
        return redirect('read1')
    return render(request,'update.html',{'data':user})    

def delete(request,id):
    user=usermodel.objects.get(id=id)
    user.delete()
    return redirect('read1')



def createstu(request):
    if request.method == "POST":
        name1 = request.POST.get('name')
        age1 = request.POST.get('age')
        email1 = request.POST.get('email')
        course1 = request.POST.get('course')

        student.objects.create(
            name=name1,
            age=age1,
            email=email1,
            course=course1
        )

        return redirect('read1')

    return render(request, "student.html")


def readstu(request):
    data = student.objects.all()
    return render(request, "studenttable.html", {'data1': data})


def updatestu(request, id):
    user = get_object_or_404(student, id=id)

    if request.method == "POST":
        user.name = request.POST.get('name')   
        user.age = request.POST.get('age')
        user.email = request.POST.get('email')
        user.course = request.POST.get('course')

        user.save()
        return redirect('read1')  

    return render(request, "student.html", {'data': user})


def deletestu(request, id):
    user = get_object_or_404(student, id=id)
    user.delete()
    return redirect('read1')


def createproduct(request):
    if request.method == "POST":
        name=request.POST.get('name')
        description=request.POST.get('description')
        price=request.POST.get('price')
        stock=request.POST.get('stock')

        product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=stock
        )
        return redirect('readproduct')
    
    return render(request,"products.html")


def readproduct(request):
    data=product.objects.all()
    return render(request,"producttable.html",{'data1':data})

def updateproduct(request,id):
    products=get_object_or_404(product,id=id)

    if request.method == "POST":
        products.price = request.POST.get('price')
        products.stock = request.POST.get('stock')
        products.save()
        return redirect('readproduct')
    return render(request,"products.html",{'data':products})


def deleteproduct(request, id):
    products = get_object_or_404(product, id=id)  
    products.delete()
    return redirect('readproduct')



def list_emp(request):
    employees = employee.objects.all()
    return render(request,'employeetable.html',{'employees':employees})

def create_emp(request):
    if request.method == "POST":
        emp_id = request.POST.get('emp_id')
        name = request.POST.get('name')
        department = request.POST.get('department')
        salary = request.POST.get('salary')
        joining_date = request.POST.get('joining_date')

        employee.objects.create(
            emp_id=emp_id,
            name=name,
            department=department,
            salary=salary,
            joining_date=joining_date
        )
        return redirect('list_emp')

    return render(request, "employee.html", {'edit_employee': False})

def update_emp(request, id):
    emp = get_object_or_404(employee, id=id)

    if request.method == "POST":
        emp.emp_id = request.POST.get('emp_id')
        emp.name = request.POST.get('name')
        emp.department = request.POST.get('department')
        emp.salary = request.POST.get('salary')
        emp.joining_date = request.POST.get('joining_date')
        emp.save()
        return redirect('list_emp')

    return render(request, 'employee.html', {'edit_employee': True, 'employee': emp})


def delete_emp(request, id):
    emp = get_object_or_404(employee, id=id)
    emp.delete()
    return redirect('list_emp')