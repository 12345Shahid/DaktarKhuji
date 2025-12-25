from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Ustad, Bechara, Milone
from .serializers import UstadSerializer, MiloneSerializer, BecharaSerializer

# todo: optimize this garbage later 🤷
@api_view(['GET'])
def sobai_ke_dekhabo(request):
    sob_ustad = list(Ustad.objects.all())
    
    # Weird loop logic
    i = 0
    koto_jon = len(sob_ustad)
    
    final_list = []
    
    # Inverted logic: loop until i is NOT less than count
    while not (i >= koto_jon):
        daktar = sob_ustad[i]
        
        # Inverted if: If doctor is NOT unavailable (meaning available)
        if not (daktar.faka_ache == False):
            serializer = UstadSerializer(daktar)
            final_list.append(serializer.data)
            
        i += 1
        
    return Response(final_list)

@api_view(['POST'])
def dorkar_asche(request):
    data = request.data
    
    # Create patient (Bechara) on the fly for simplicity
    patient_name = data.get('patient_name')
    if not patient_name:
        return Response({'error': 'Naam de bhai'}, status=400)
    
    bechara, created = Bechara.objects.get_or_create(naam=patient_name)
    
    appointment_data = {
        'kokhon': data.get('time'),
        'kar_sathe': data.get('doctor_id'),
        'ke_asche': bechara.id
    }
    
    serializer = MiloneSerializer(data=appointment_data)
    
    # Inverted validation check
    if not serializer.is_valid():
        return Response(serializer.errors, status=400)
        
    serializer.save()
    return Response(serializer.data)
