from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserSerializer,ProcessesSerializer
from .models import UserDetails,ProcessesDetails
import psutil
import platform,socket

# Create your views here.

@api_view(['GET'])
def hello_world(request):
    return Response(data={"message": "Hello World"})


@api_view(['GET'])
def users_list(request):
    usernameList = set()
    user_data = [] # For adding data in UserDetails model
    names_and_processes = [] # For storing processes related to each user

    processes_list = list(psutil.process_iter(['pid', 'name', 'memory_info', 'username']))


    for processes in processes_list:
        # try:
        if processes.info['username']:
            p = psutil.Process(processes.info['pid'])
            # name_and_process = (processes.info['name'],processes.info['username'])
            usernameList.add(processes.info['username'])
            # names_and_processes.append(name_and_process)
            
        # except:
            continue
    
    for username in usernameList:
        user_exists = UserDetails.objects.filter(user_name=username).exists()
        
        if not user_exists:
            user_data.append({"user_name": username})
    serializer = UserSerializer(data=user_data,many=True)

    
    if serializer.is_valid():
        serializer.save()

        for processes in processes_list:
            if not processes.info['name']:
                continue

            try:
                process_data = ProcessesDetails.objects.create(PID=processes.info['pid'],
                                                                        Name=processes.info['name'],
                                                                        Memory_Usage=processes.info['memory_info'].rss/(1024*1024),
                                                                        CPU_Usage=p.cpu_percent(interval=0.1),
                                                                        usr_name=UserDetails.objects.get(user_name=processes.info['username']))
            except:
                continue
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)
    # else:
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_users(request):
    try:
        users = UserDetails.objects.all()
        serializer = UserSerializer(users, many=True)
        return render(request, 'users.html', {'users': serializer.data})
    
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def list_single_user(request,pk):
    try:
        user = UserDetails.objects.get(id=pk)
        serializer = UserSerializer(user)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except:
        return Response(data={"error": "User does not exist"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_user_processes(request,pk):
    try:
        processes = ProcessesDetails.objects.filter(usr_name=pk)
        serializer = ProcessesSerializer(processes,many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    except:
        return Response(data={"error": "Processes with the mentioned user id do not exist"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def list_system_info(request,pk):
    try:
        data = {"Name": socket.gethostname(), \
                "Operating System": platform.platform(),\
                    "Processor": platform.processor(),\
                    "Number of cores": psutil.cpu_count(logical=False),\
                    "Number of threads": psutil.cpu_count(logical=True),\
                        "RAM (GB)": round(psutil.virtual_memory().total / (1024.0 **3)),\
                        "Used RAM (GB)": round(psutil.virtual_memory().used / (1024.0 **3)),\
                        "Available RAM (GB)": round(psutil.virtual_memory().available / (1024.0 **3))}
        
        return Response(data=data, status=status.HTTP_200_OK)
    
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
