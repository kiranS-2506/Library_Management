# from django.shortcuts import render
# from rest_framework.response import Response
# from rest_framework.views import APIView
# from .Validators import CustomUserRegisterValidators,LoginValidators,BookValidator,BookIssueValidators,ReturnBookValidator
# from core.exception import SerializerError
# from .models import CustomUser,Book,BookIssue
# from rest_framework import status
# from core.utils import *
# from rest_framework_simplejwt.authentication import JWTAuthentication
# from rest_framework.permissions import IsAuthenticated
# # from rest_framework import authentication
# from django.contrib.auth import authenticate
# from core.general import *
# from .serializers import BookSerializer,BookIssueSeralizer
# from django.db.models import Q
# from core.utils import CustomPageNumberPagination
# # from ganeshcustomeresponse import CustomResponseHandler
# # Create your views here.

# class RegisterUser(APIView):
#     def post(self,request):
#         try:
#             validator = CustomUserRegisterValidators(data = request.data)
#             if not validator.is_valid():
#                 raise SerializerError(validator.errors)
            
#             validator_data = validator.validated_data
#             if CustomUser.objects.filter(username = validator_data['username']).exists():
#                 return Response(error_response(message="User_Name Already Exists",errors="Mobile Already Exists"),
#                         status=status.HTTP_400_BAD_REQUEST)
            
#             if  CustomUser.objects.filter(mobile = validator_data['mobile']).exists():
#                 return Response(
#                         error_response(message="Mobile Already Exists", errors="Mobile Already Exists"),
#                         status=status.HTTP_400_BAD_REQUEST
#                     )
#             if CustomUser.objects.filter(email =  validator_data['email']).exists():
#                 return Response(
#                         error_response(message="Email Already Exists", errors="Email Already Exists"),
#                         status=status.HTTP_400_BAD_REQUEST
#                     )
#             password = validator_data.pop('password')
#             user = CustomUser.objects.create(**validator_data)
#             user.set_password(password)
#             user.save()
#             return Response(
#                     success_response(
#                         message="User registered successfully",
#                         data={
#                             "id": str(user.id),
#                             "email": user.email,
#                             "mobile": user.mobile,
#                             "role": user.role,
#                             "username":user.username
#                         }
#                     ),
#                     status=status.HTTP_201_CREATED
#                 )
#         except Exception as e:
#             return Response(
#                 error_response(
#                     message='Something went wrong',
#                     errors=str(e)
#                 ),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )

# class LoginUser(APIView):
#     authentication_classes = []
#     permission_classes = []
#     def post(self,request):
#         try:
#             validator = LoginValidators(data = request.data)
#             if not validator.is_valid():
#                 raise SerializerError(validator.errors)
#             validate_data = validator.validated_data
#             email = validate_data['email']
#             pwd = validate_data['password']
#             try:
#                  user = CustomUser.objects.get(email=email)
#             except CustomUser.DoesNotExist:
#                 return Response(
#                     error_response(
#                         message="No User Found with the given email.",
#                         errors="No User Found with the given email."
#                     ),
#                     status=status.HTTP_404_NOT_FOUND
#                 )
#             user = authenticate(username = email,password = pwd)
#             if not user:
#                 return Response(
#                     error_response(
#                        message="Invalid email or password.",
#                         errors={"Password": ["Incorrect Password"]}
#                     ),
#                     status=status.HTTP_401_UNAUTHORIZED
#                 )
#             tokens = get_tokens_for_user(user)
#             return Response(
#                 success_response(
#                     message="Login successful",
#                     data=tokens
#                 ),
#                 status=status.HTTP_200_OK
#             )

            

            
#         except Exception as e:
#              return Response(
#                 error_response(
#                     message="Something went wrong",
#                     errors=str(e)
#                 ),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )

            
# class BookGetApi(APIView):
#     authenticate_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]
#     pagination_class = CustomPageNumberPagination


#     def get(self,request):
#         try:
#             obj = Book.objects.all()
#             if obj:
#                 paginator = self.pagination_class()
#                 paginated_queryset = paginator.paginate_queryset(obj, request) 
#                 serializer = BookSerializer(
#                     paginated_queryset,
#                     many=True,
#                     context={
#                         'request': request,
#                         'filters': request.query_params
#                     }
#                 )
#                 paginated_data = paginator.get_paginated_response(serializer.data)

#                 return Response(
#                     success_response(message="books fetched successfully", data=paginated_data.data),
#                     status=status.HTTP_200_OK
#                 )
#             else:
#                 return Response(
#                     success_response(message="books data  empty", data=[]),
#                     status=status.HTTP_200_OK
#                 )

                
#         except Exception as e:
#             return Response(
#                 error_response(message="Something went wrong", errors=str(e)),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )
#     def post(self,request):
#         try:
#             print(request.user.role)
            
#             if request.user.role not in ['librarian','admin']:
#                  return Response(
#                 error_response(message="Sorry student can not be add books only librarian and admin added books ", errors='authentications error'),
#                 status=status.HTTP_401_UNAUTHORIZED
#             )
#             validator = BookValidator(data = request.data)
               
#             if validator.is_valid():
#                 validator_data = validator.validated_data
#                 al_book = Book.objects.filter(title = validator_data['title'],author = validator_data['author']).first()
#                 if  not al_book:
#                     book = Book.objects.create(**validator_data)
#                     book.save()
#                     return Response(
#                                 success_response(message="Book added successfull", data = validator_data),
#                                 status=status.HTTP_201_CREATED)
#                 al_book.quantity += 1
#                 al_book.save()
#                 return Response(
#                             success_response(message="Book quntity added successfull", data = validator_data),
#                             status=status.HTTP_201_CREATED)
               
               
                
#             raise SerializerError(validator.errors)
#         except Exception as e:
#             return Response(
#                 error_response(message="Something went wrong", errors=str(e)),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        



# class BookRd(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]
#     def get(self,request,id):
#         try:
#             obj = Book.objects.get(id = id)
#             serializer = BookSerializer(obj)
#             return Response(
#                 success_response(message=" Book fetched successfully", data=serializer.data),
#                 status=status.HTTP_200_OK
#             )
#         except Book.DoesNotExist:
#             return Response(
#                 error_response(message="book not found",errors = "book not found"),
#                             status = status.HTTP_404_NOT_FOUND
#                             )
#     def put(self,request,id):
#         try:
#             obj = Book.objects.get(id = id)
#             if request.user.role not in ['librarian','admin']:
#                  return Response(
#                 error_response(message="Sorry student can not be add books only librarian and admin added books ", errors='authentications error'),
#                 status=status.HTTP_401_UNAUTHORIZED
#             )
#             validatar  = BookValidator(data = request.data)
#             if validatar.is_valid():
#                 validate = validatar.validated_data
#                 book = Book.objects.update(**validate)
#                 book.save()
#                 return Response(
#                     success_response(message="Book updated successfull", data = validate),
#                     status=status.HTTP_201_CREATED)
#             raise SerializerError(validatar.errors)
#         except Book.DoesNotExist:
#             return Response(
#                 error_response(message="book not found",errors = "book not found"),
#                             status = status.HTTP_404_NOT_FOUND
#                             )
        
#     def delete(self,request,id):
#         try:
#             obj = Book.objects.get(id=id)
#             obj.delete()
#             return Response(
#                     success_response(message="Book deleted successfull", data = {}),
#                     status=status.HTTP_303_SEE_OTHER)
#         except Book.DoesNotExist:
#              return Response(
#                 error_response(message="book not found",errors = "book not found"),
#                             status = status.HTTP_404_NOT_FOUND
#                             )
        

# class GetBookIssueAll(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]
#     def get(self,request):
#         try:
#             obj = BookIssue.objects.all()
#             if request.user.role not in ['librain','admin']:
#                   return Response(
#                 error_response(message="Sorry student can not access this data only librarian and admin have access ", errors='authentications error'),
#                 status=status.HTTP_401_UNAUTHORIZED
#             )
#             serializer = BookIssueSeralizer(obj,many=True)
#             return Response(
#                 success_response(message=" Bookissues data fetched successfully", data=serializer.data),
#                 status=status.HTTP_200_OK
#             )
#         except Exception as e:
#             return Response(
#                 error_response(message="Something went wrong", errors=str(e)),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR
#             )
        


# class BookSearch(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]
#     def get(self,request):
#         try:
#             params = request.query_params
#             search = params.get('search')
#             obj = Book.objects.all()
#             if search:
#                 obj = obj.filter(Q(title__icontains=search)|
#                                  Q(author__icontains=search))
#             print(len(obj))
#             if len(obj)==0:
#                 return Response(
#                     error_response(message="Book not found", errors="Book not found"),
#                     status=status.HTTP_404_NOT_FOUND
#                 )
            
#             serializer = BookSerializer(obj,many = True)   
#             return Response(
#                 success_response(message=" Book fetched successfully", data=serializer.data),
#                 status=status.HTTP_200_OK
#             )
#         except Exception as e:
#             return Response(
#                 error_response(message="Something went wrong", errors=str(e)),
#                 status=status.HTTP_500_INTERNAL_SERVER_ERROR)


# class IssueBookAPI(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def post(self, request):
#         print(request.user.id)

#         validator = BookIssueValidators(data=request.data)
#         if not validator.is_valid():
#            return Response(
#                 error_response(message="In Valid Data",errors = validator.errors),
#                             status = status.HTTP_404_NOT_FOUND
#                             )
        
#         user_id = request.user.id
#         book_id = validator.validated_data['book']
#         print(book_id)


#         try:
#             book = Book.objects.get(id=book_id)
#         except Book.DoesNotExist:
#            return Response(
#                 error_response(message="book not found",errors = "book not found"),
#                             status = status.HTTP_404_NOT_FOUND
#                             )

#         if book.quantity == 0:
#             return Response(
#                 error_response(message="book is not available Now try another day",errors = "book is not available Now"),
#                             status = status.HTTP_404_NOT_FOUND
#                             )
#         alredy_bookissued = BookIssue.objects.filter(
#             user_id = request.user.id,
#             book_id = book_id,
#             is_issued = True,
#             is_returned = False

#         )
#         if alredy_bookissued:
#             return Response(
#                 error_response(message="book is alredy issued! please return book as soon posible",errors = "book is alredy issued"),
#                             status = status.HTTP_201_CREATED
#                             )

#         issue = BookIssue.objects.create(
#             user_id=user_id,
#             book_id=book_id,
#             is_issued=True,
#             is_returned=False
#         )

#         return Response(
#                     success_response(message="Book issued successfull! please return book as soon posible", data = {'msg':'"Book issued successfull!'}),
#                     status=status.HTTP_202_ACCEPTED)
    
# class BookReportApi(APIView):
#     authentication_classes = [JWTAuthentication]
#     permission_classes = [IsAuthenticated]

#     def post(self, request):

#         validator = ReturnBookValidator(data=request.data)
#         if not validator.is_valid():
#             return Response(
#                 error_response(
#                     message="Invalid Data",
#                     errors=validator.errors
#                 ),
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         issue_id = validator.validated_data.get('id')
#         try:
#             issue = BookIssue.objects.get(id=issue_id, user=request.user)
#         except BookIssue.DoesNotExist:
#             return Response(
#                 error_response(message="Invalid issue ID", errors="Record not found"),
#                 status=status.HTTP_404_NOT_FOUND
#             )
#         if issue.is_returned:
#             return Response(
#                 error_response(message="Book already returned", errors="Duplicate return attempt"),
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         if not issue.is_issued:
#             return Response(
#                 error_response(message="Book is not currently issued", errors="Not issued"),
#                 status=status.HTTP_400_BAD_REQUEST
#             )

#         issue.is_returned = True
#         issue.is_issued = False
#         issue.save()

#         return Response(
#             success_response(
#                 message="Book returned successfully",
#                 data={"issue_id": issue_id}
#             ),
#             status=status.HTTP_200_OK
#         )
