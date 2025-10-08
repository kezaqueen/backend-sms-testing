from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import User, USSDSession, SMSLog, FuelPrice
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

@csrf_exempt
def handle_registration(request):
    logger.info(f"Request method: {request.method}, POST data: {request.POST}")
    try:
        session_id = request.POST.get('sessionId')
        phone_number = request.POST.get('phoneNumber')
        text = request.POST.get('text', '')
        logger.info(f"Received: sessionId={session_id}, phoneNumber={phone_number}, text={text}")

        if not session_id or not phone_number:
            logger.error("Missing sessionId or phoneNumber")
            return HttpResponse("END Missing parameters", content_type='text/plain', status=400)

        text_parts = text.strip().split('*') if text else []
        session, _ = USSDSession.objects.get_or_create(
            session_id=session_id,
            defaults={'phone_number': phone_number, 'data': {}}
        )

        user = User.objects.filter(phone_number=phone_number).first()

        if not text_parts:
            if user and user.status == 'subscribed':
                session.data['step'] = 'menu'
                session.save()
                response = f"CON Welcome back, {user.name}! Choose an option:\n1. Check Fuel Price\n2. Unsubscribe"
                return HttpResponse(response, content_type='text/plain')
            else:
                session.data['step'] = 'name'
                session.save()
                response = "CON Welcome to FuelFlash. Enter your full name:"
                return HttpResponse(response, content_type='text/plain')

        current_step = session.data.get('step', 'name')

        if current_step == 'name':
            name = text_parts[-1].strip()
            if not name:
                response = "CON Please enter a valid name:"
                return HttpResponse(response, content_type='text/plain')

            if user:
                user.name = name
                user.status = 'subscribed'
                user.save()
            else:
                user = User.objects.create(
                    phone_number=phone_number,
                    name=name,
                    status='subscribed'
                )

            default_price, _ = FuelPrice.objects.get_or_create(
                fuel_type='Unknown',
                defaults={'price': 0.00}
            )
            SMSLog.objects.create(
                user=user,
                price=default_price,
                message_body=f"Welcome {name}! You are now subscribed to FuelFlash. You will receive price updates.",
                sent_at=timezone.now(),
                status='logged'
            )

            session.data['step'] = 'menu'
            session.save()
            response = f"CON Welcome, {name}! Choose an option:\n1. Check Fuel Price\n2. Unsubscribe"
            return HttpResponse(response, content_type='text/plain')

        elif current_step == 'menu':
            choice = text_parts[-1].strip()
            if choice == '1':
                prices = FuelPrice.objects.filter(fuel_type__iexact='petrol') | FuelPrice.objects.filter(fuel_type__iexact='diesel')
                if not prices.exists():
                    response = "END No fuel prices available at the moment."
                else:
                    price_lines = []
                    for price in prices:
                        price_lines.append(f"{price.fuel_type}: {price.price} per liter")
                    price_message = "\n".join(price_lines)
                    response = f"END Current fuel prices:\n{price_message}"
                session.delete()
                return HttpResponse(response, content_type='text/plain')
            elif choice == '2':
                if user:
                    user.status = 'unsubscribed'
                    user.save()
                    SMSLog.objects.create(
                        user=user,
                        price=None,
                        message_body=f"Goodbye {user.name}! You have unsubscribed from FuelFlash.",
                        sent_at=timezone.now(),
                        status='logged'
                    )
                response = "END You have successfully unsubscribed from FuelFlash."
                session.delete()
                return HttpResponse(response, content_type='text/plain')
            else:
                response = "CON Invalid choice. Please select:\n1. Check Fuel Price\n2. Unsubscribe"
                return HttpResponse(response, content_type='text/plain')

        else:
            session.delete()
            return HttpResponse("END Invalid session state.", content_type='text/plain')

    except Exception as e:
        logger.error(f"USSD Error: {str(e)}")
        if 'session' in locals():
            session.delete()
        return HttpResponse(f"END Error: {str(e)}", content_type='text/plain', status=500)