from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Resume
from .forms import ResumeForm
from django.template.loader import render_to_string
import pdfkit
from django.shortcuts import render, redirect, get_object_or_404

def resume_form(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            # Save the form data into the Resume model
            form.save()
            return redirect('resume_list')  # Redirect to the list of resumes after saving
    else:
        form = ResumeForm()  # Create an empty form for GET requests
    
    return render(request, 'resumes/resume_form.html', {'form': form})

def update_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            return redirect('view_resume', resume_id=resume.id)
    else:
        form = ResumeForm(instance=resume)
    return render(request, 'resumes/resume_form.html', {'form': form, 'update': True})



    # Pass to template
def view_resume(request, resume_id):
    resume = Resume.objects.get(id=resume_id)
    
    # If you want to show skills individually, you can just use these fields:
    skills = [resume.skill1, resume.skill2, resume.skill3, resume.skill4]
    
    # No splitting needed for other fields either:
    experience = resume.experience.splitlines() if resume.experience else []
    education = resume.education.splitlines() if resume.education else []
    personal_statement = resume.personal_statement if resume.personal_statement else ''
    languages = resume.languages.split(",") if resume.languages else []
    hobbies = resume.hobbies.split(",") if resume.hobbies else []
    certifications = resume.certifications.split(",") if resume.certifications else []
    references = resume.references.splitlines() if resume.references else []

    return render(request, 'resumes/view_resume.html', {
        'resume': resume,
        'skills': skills,
        'experience': experience,
        'education': education,
        'personal_statement': personal_statement,
        'languages': languages,
        'hobbies': hobbies,
        'certifications': certifications,
        'references': references,
    })





def update_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            return redirect('view_resume', resume_id=resume.id)
    else:
        form = ResumeForm(instance=resume)
    return render(request, 'resumes/resume_form.html', {'form': form, 'update': True})

def delete_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    if request.method == 'POST':
        resume.delete()
        return redirect('resume_list')
    return render(request, 'resumes/delete_confirm.html', {'resume': resume})

def resume_list(request):
    resumes = Resume.objects.all()
    return render(request, 'resumes/resume_list.html', {'resumes': resumes})

import pdfkit

config = pdfkit.configuration(wkhtmltopdf=r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe")

def download_resume(request, resume_id):
    resume = Resume.objects.get(id=resume_id)
    html = render_to_string('resumes/pdf_template.html', {'resume': resume})
    pdf = pdfkit.from_string(html, False, configuration=config)
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="resume.pdf"'
    return response

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Homepage
def home(request):
    return render(request, 'home.html')

# views.py

from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .forms import SignUpForm  # Assuming you're using a custom SignUpForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Create the user
            user = form.save()
            # Log the user in after registration
            login(request, user)
            # Redirect to the home page or dashboard after successful sign up
            return redirect('home')  # Or any other URL you want to redirect to
    else:
        form = SignUpForm()

    return render(request, 'resumes/signup.html', {'form': form})



from django.contrib.auth import logout
from django.shortcuts import redirect

# views.py

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            # Authenticate the user
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            if user is not None:
                # Log the user in
                login(request, user)
                return redirect('home')  # Redirect to the home page after successful login
            else:
                form.add_error(None, "Invalid username or password.")
        else:
            form.add_error(None, "Invalid form input.")
    else:
        form = AuthenticationForm()

    return render(request, 'resumes/login.html', {'form': form})


from django.shortcuts import render, redirect
from .models import Resume
from .forms import ResumeForm

def resume_form(request):
    if request.method == "POST":
        form = ResumeForm(request.POST)
        if form.is_valid():
            form.save()  # This saves the full_name along with other data
            return redirect('resume_list')  # Redirect to the resume list after saving
    else:
        form = ResumeForm()

    return render(request, 'resumes/resume_form.html', {'form': form})

def resume_list(request):
    resumes = Resume.objects.all()  # Fetch all resumes from the database
    return render(request, 'resumes/resume_list.html', {'resumes': resumes})
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm  # Assuming you're using the updated SignUpForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Create the user and log them in
            user = form.save()
            login(request, user)
            # Redirect to the home page after successful signup
            return redirect('home')  # Or any other URL you want to redirect to
    else:
        form = SignUpForm()

    return render(request, 'resumes/signup.html', {'form': form})
