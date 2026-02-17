from django.shortcuts import render,redirect
from django.views import View
from .models import CalculatorHistory

# Create your views here.

class HomeView(View):

    def get(self,request,*args,**kwargs):

        data={'title':'Home','page':'home'}

        return render(request,'app/home.html',context=data)
    
class FeedbackView(View):
    def get(self,request,*args,**kwargs):

        data= {'title':'Feedback','page':'feedback'}

        return render(request,'app/feedback.html',context=data)
    
    def post(self,request,*args,**kwargs):

        email=request.POST.get('email')
        feedback=request.POST.get('feedback')

        print(email)
        
        print(feedback)
        
        return redirect('home')
    
class CalculatorView(View):

    def get(self,request,*args,**kwargs):

        history=request.GET.get('history')

        if history:

            calculations=CalculatorHistory.objects.all()


        data={'title':'Calculator','page':'calculator','calculations':calculations if history else None}

        return render(request,'app/calculator.html',context=data)
    
    def post(self,request,*args,**kwargs):

        expression=request.POST.get('expression')
        
        try:

            result=eval(expression)

            CalculatorHistory.objects.create(expression=expression)

        except:

        

            result='Invalid Input'

        data={'result':result,'title':'Calculator','page':'calculator'}

        return render(request,'app/calculator.html',context=data)
    
class AreaCalculatorView(View):

    def get(self,request,*args,**kwargs):

        shape=request.GET.get('shape')

        data={'title':'Area Calculator','page':'area-calculator','shape':shape}

        return render(request,'app/area-calculator.html',context=data)
    def post(self,request,*args,**kwaegs):

        shape=request.POST.get('shape')

        if shape == 'circle':

            radius=eval(request.POST.get('radius'))

            area=3.14*radius**2

        elif shape == 'triangle':

            base=eval(request.POST.get('base'))

            height=eval(request.POST.get('height'))

            area=0.5*base*height

        elif shape == 'rectangle':

            length=eval(request.POST.get('length'))

            breadth=eval(request.POST.get('breadth'))

            area=length*breadth

        data = {'area':area ,'shape':shape,
                
                'radius':radius if shape == 'circle' else None,

                'length':length if shape == 'rectangle' else None,

                'breadth':breadth if shape == 'rectangle' else None,

                'base':base if shape == 'triangle' else None,
                
                'height':height if shape == 'triangle' else None}

        return render(request,'app/area-calculator.html',context=data)

class TemperatureConverterView(View):

    def get(self,request,*args,**kwargs):

        item = request.GET.get('item')


        data = {'title' : 'Temperature Converter','page':'temperature-calculator','item':item }

        return render(request,'app/temperature-converter.html',context=data)
    
    
    def post(self,request,*args,**kwargs):

        item = request.POST.get('item')

        if item == 'fahrenheit':

            degree = eval(request.POST.get('degree'))

            converted = (degree * 9/5) + 32

        elif item == 'degree':

            fahrenheit = eval(request.POST.get('fahrenheit'))

            converted = (fahrenheit - 32) * 5/9

        data = {'converted':converted,'item':item,
                'degree':degree if item == 'fahrenheit' else None,
                'fahrenheit':fahrenheit if item == 'degree' else None
                }

        return render(request,'app/temperature-converter.html',context=data)
    

class HistoryDetailView(View):

    def get(self,request,*args,**kwargs):

        id=kwargs.get('id')

        calculation=CalculatorHistory.objects.get(id=id)

        expression=calculation.expression

        data={'title':'Calculator','page':'calculator','expression':expression}

        return render(request,'app/calculator.html',context=data)