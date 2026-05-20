from django.shortcuts import render




def student_form(request):
    data = {}
    error = ""
    if request.method == 'POST':
        name = request.POST.get('name') or 'guest'
        email = request.POST.get('email')
        age = request.POST.get('age')
        phone_number = request.POST.get('phone_number')

        if not email or not age or not phone_number:
            error = "All fields are required"
        else:
           data = {
                  "name": name,
                  "email": email,
                  "age":age,
                   "phone_number": phone_number
            }
           print("Name:", name)
           print("Email:", email)
           print("Age:", age)
           print("Phone_number:",phone_number)


    return render(request,'form.html',{'data':data,'error':error})