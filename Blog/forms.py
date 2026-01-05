from django import forms



class CommentForm(forms.Form):
    fullname = forms.CharField(max_length=200,label="Your Name",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"Your Name" }))
    phone_number = forms.CharField(max_length=11,label="Phone Number",widget=forms.TextInput(attrs={"class":"form-control","placeholder":"Your Number"}))
    comment = forms.CharField(label="Your Comment",widget=forms.Textarea(attrs={"class":"form-control","placeholder":"Your Comment is Here","rows":4 }))