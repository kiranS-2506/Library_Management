from rest_framework import serializers
from .models import CustomUser,Book,UserRole
import re


def email_validator(email):
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        raise serializers.ValidationError("Enter a valid Email Format.")
    return email
    
def validate_password(password):
    if len(password) < 5:
        raise serializers.ValidationError(
            ('Password must be at least 5 characters long.'),
            code='password_length'
        )
    password_regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'
    if not re.match(password_regex, password):
        raise serializers.ValidationError(('Password must contain at least one lowercase letter, one uppercase letter, one number, and one special character.'), 
                                          code='password_complexity')
    return password
def validate_mobile(number):
    """
    Validates an Indian mobile number (10 digits, optional +91).
    Returns the number if valid, raises ValueError if invalid.
    """
    pattern = r'^(\+91)?[6-9]\d{9}$'
    if re.fullmatch(pattern, number):
        return number
    else:
        raise serializers.ValidationError("Invalid mobile number. Must be 10 digits, starting with 6-9, optional +91.")



class CustomUserRegisterValidators(serializers.Serializer):
    username = serializers.CharField(required = True,allow_null = False,allow_blank = False,error_messages = {
        'NULL':'user name could not allow null value',
        'Blank': 'user name could not allow blank',
        'required':'user name required'
    })
    email = serializers.CharField(required = True, allow_blank = False,allow_null= False,error_messages = {
        'NULL':'user name could not allow null value',
        'Blank': 'user name could not allow blank',
        'required':'user name required'},validators=[email_validator])
    password = serializers.CharField(required=True, allow_null=False, allow_blank=False, min_length=8, error_messages={
        "required": "Password is a required field.",
        "null": "Password field cannot be null.",
        "blank": "Password field cannot be empty."
    }, validators=[validate_password])

    mobile = serializers.CharField(max_length=10, required = True, allow_null=True, allow_blank=True, error_messages={
        'required':'Mobile is required',
        'null':'Mobile cannot be null',
        'blank':'Mobile cannot be blank'
    }, validators=[validate_mobile])
    role = serializers.ChoiceField(choices=UserRole.choices,default = UserRole.STUDENT ,required=False,error_messages={
            'required': 'User role is required.',
            'invalid_choice': 'Invalid user role. Choose from admin, Librarian, or student.'
        }
    )



class LoginValidators(serializers.Serializer):
    email = serializers.CharField(required = True, allow_blank = False,allow_null= False,error_messages = {
        'NULL':'user name could not allow null value',
        'Blank': 'user name could not allow blank',
        'required':'user name required'},validators=[email_validator])
    password = serializers.CharField(required=True, allow_null=False, allow_blank=False, min_length=8, error_messages={
        "required": "Password is a required field.",
        "null": "Password field cannot be null.",
        "blank": "Password field cannot be empty."
    })



class BookValidator(serializers.Serializer):
    title = serializers.CharField(required = True,allow_null = False,allow_blank = False,error_messages = {
        'NULL':'Title could not allow null value',
        'Blank': 'title could not allow blank',
        'required':'title required'
    })
    author = serializers.CharField(required = True,allow_null = False,allow_blank = False,error_messages = {
        'NULL':'author could not allow null value',
        'Blank': 'author could not allow blank',
        'required':'author required'
    })



class BookIssueValidators(serializers.Serializer):
    # user_id = serializers.UUIDField(required=True, error_messages={
    #     'required': 'User ID is required.',
    #     'invalid': 'Enter a valid User ID.'
    # })
    book = serializers.UUIDField(required=True, error_messages={
        'required': 'Book ID is required.',
        'invalid': 'Enter a valid Book ID.'
    })
    is_issued = serializers.BooleanField(default=False)
    is_returned = serializers.BooleanField(default=False)


class ReturnBookValidator(serializers.Serializer):
    id = serializers.CharField(required=True,allow_blank=False,
        error_messages={
            "required": "Book issue ID is required.",
            "blank": "Book issue ID cannot be empty."
        }
    )

