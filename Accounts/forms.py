from django import forms
from . models import Account_model
class Registration_Form(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder':'Enter Password',
       
    }))
    confirm_password=forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder':'Confirm Password'
    }))
    class Meta:
        model=Account_model
        fields=['first_name','last_name','email','phone_number','password','confirm_password']

    def __init__(self,*args,**kwargs):
        super(Registration_Form,self).__init__(*args,**kwargs)
        self.fields['first_name'].widget.attrs['placeholder']='Enter the first name'
        self.fields['last_name'].widget.attrs['placeholder']='Enter last name'
        self.fields['email'].widget.attrs['placeholder']='Enter email'
        self.fields['phone_number'].widget.attrs['placeholder']='Enter Phone number'
       
        for i in self.fields:
            self.fields[i].widget.attrs['class']='form-control'

    def clean(self):
        cleaned_data=super(Registration_Form,self).clean()
        password=cleaned_data.get('password')
        confirm_password=cleaned_data.get('confirm_password')

        if password!=confirm_password:
            raise forms.ValidationError('password doesnot match')
        
