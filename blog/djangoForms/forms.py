from django import forms


class MyForm(forms.Form):

    Name = forms.CharField(max_length=100, label = 'UserName')
    Age = forms.IntegerField()
    password = forms.CharField(max_length=100, widget=forms.PasswordInput)
    email = forms.EmailField(widget=forms.EmailInput)
    gender = forms.ChoiceField(choices=[('Male','Male'),('Female','Female'),('Other','Other')],
                               widget=forms.RadioSelect)
    course = forms.ChoiceField(choices=[('python','python'),('Java','Java'),('SQL','SQL')])
    skills = forms.MultipleChoiceField(choices=[('python','python'),('Java','Java'),('SQL','SQL')])
    Qualification = forms.ChoiceField(choices=[('Name','Name'),('Age','Age'),('Place','Place')],
                                     widget=forms.CheckboxSelectMultiple )
    image = forms.ImageField()
    file = forms.FileField()
    acknowledgement = forms.BooleanField(label='I acknowledged the above condition')

# Name , Age, password, email -- If you give small letter also, It will show in caps
# In radio button, combo box -- we are passing the list like, ('Male','Male') ---
# -------- one Male - value ||  other Male - Label Name