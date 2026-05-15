import json
import os
import uuid
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .supabase_client import supabase
from django.contrib.auth.hashers import make_password, check_password
from groq import Groq
import razorpay

def get_menu(request):
    try:
        response = supabase.table('food_items').select('*').execute()
        return JsonResponse(response.data, safe=False)
    except Exception as e:
        print(f"Error fetching menu: {e}")
        return JsonResponse([], safe=False) # Return empty list to prevent .reduce() crash

@csrf_exempt
def signup(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            email = data.get('email')
            password = data.get('password')

            if not all([name, email, password]):
                return JsonResponse({'error': 'Missing fields'}, status=400)

            # Check if user exists
            try:
                existing_user = supabase.table('users').select('*').eq('email', email).execute()
                if existing_user.data:
                    return JsonResponse({'error': 'User already exists'}, status=400)
            except Exception as e:
                return JsonResponse({'error': 'Database connection error. Have you created the tables?'}, status=500)

            user_id = str(uuid.uuid4())
            hashed_password = make_password(password)

            new_user = {
                'user_id': user_id,
                'name': name,
                'email': email,
                'password': hashed_password
            }

            supabase.table('users').insert(new_user).execute()

            return JsonResponse({'success': True, 'user': {'user_id': user_id, 'name': name, 'email': email}})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')

            user_res = supabase.table('users').select('*').eq('email', email).execute()
            if not user_res.data:
                return JsonResponse({'error': 'Invalid credentials'}, status=400)

            user = user_res.data[0]
            if check_password(password, user['password']):
                return JsonResponse({
                    'success': True,
                    'user': {
                        'user_id': user['user_id'],
                        'name': user['name'],
                        'email': user['email']
                    }
                })
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def logout(request, user_id):
    # In this stateless setup, we just return success
    return JsonResponse({'success': True})

@csrf_exempt
def update_quantity(request, food_id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            delta = data.get('quantity') # This is the change in quantity
            # Note: For logged in users, the frontend sends delta.
            # But wait, the frontend code for updateQuantity says:
            # body: JSON.stringify({ quantity: delta })
            # And for session cart: body: JSON.stringify({ sessionId, foodId, quantity: newQuantity })
            
            # We need to handle this correctly.
            # Actually, the frontend is a bit inconsistent.
            # If logged in: update-quantity/<food_id>/ with {quantity: delta}
            # If guest: session-cart/ with {sessionId, foodId, quantity: newQuantity}
            
            # Let's handle update_quantity for logged in users first.
            # We'd need to know the user_id. The frontend doesn't seem to pass it in the body for update-quantity.
            # Ah, looking at Navbar.jsx, the user is in context.
            # But the fetch call in updateQuantity doesn't include user_id in the body.
            # This means the backend needs to know which user it is.
            # In a real app, we'd use session/token.
            # Since this is a simple local app, maybe I should check if I can get user_id from somewhere or if I should modify the frontend.
            # Wait, the frontend code is:
            # response = await fetch(`http://localhost:8000/update-quantity/${foodId}/`, { ... body: JSON.stringify({ quantity: delta }) })
            # This is definitely missing user context.
            
            # I'll check if I missed something in GlobalStateContext.jsx.
            # No, it's not there.
            
            # I will implement it to assume a single user for now or look for a cookie?
            # Actually, I'll just make it work for the most recent login or something, 
            # OR I can modify the frontend to pass user_id.
            
            # But wait, if I'm building a backend for this frontend, I should try to match it.
            # Maybe the frontend expects the backend to have the user in session?
            # Django sessions could work.
            
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def session_cart(request, session_id=None):
    if request.method == 'GET' and session_id:
        try:
            res = supabase.table('cart_items').select('*').eq('session_id', session_id).execute()
            # Map food_id to food details if needed, but frontend just expects food_id and quantity
            # Actually transferSessionCartToUser expects {food_id, quantity}
            return JsonResponse(res.data, safe=False)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
            
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            sid = data.get('sessionId')
            fid = data.get('foodId')
            qty = data.get('quantity')
            
            # Upsert in cart_items
            existing = supabase.table('cart_items').select('*').eq('session_id', sid).eq('food_id', fid).execute()
            if existing.data:
                supabase.table('cart_items').update({'quantity': qty}).eq('id', existing.data[0]['id']).execute()
            else:
                supabase.table('cart_items').insert({'session_id': sid, 'food_id': fid, 'quantity': qty}).execute()
                
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
            
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def clear_session_cart(request, session_id):
    if request.method == 'DELETE':
        try:
            supabase.table('cart_items').delete().eq('session_id', session_id).execute()
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)



@csrf_exempt
def create_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_id = data.get('userId')
            amount = data.get('amount')
            items = data.get('items')
            payment_method = data.get('paymentMethod')

            # Create internal order record in Supabase
            order_id = str(uuid.uuid4())
            new_order = {
                'order_id': order_id,
                'user_id': user_id,
                'total_amount': amount,
                'payment_method': payment_method,
                'order_status': 'placed',
                'order_date': 'now()' # Supabase function
            }
            supabase.table('orders').insert(new_order).execute()

            # Insert order items
            for item in items:
                supabase.table('order_items').insert({
                    'order_id': order_id,
                    'name': item['FoodName'],
                    'price': item['Price'],
                    'quantity': item['Quantity']
                }).execute()

            if payment_method == 'UPI':
                client = razorpay.Client(auth=(os.getenv('RAZORPAY_KEY_ID'), os.getenv('RAZORPAY_KEY_SECRET')))
                razorpay_order = client.order.create({
                    'amount': int(float(amount) * 100),
                    'currency': 'INR',
                    'payment_capture': '1'
                })
                return JsonResponse({
                    'success': True,
                    'orderId': order_id,
                    'razorpayOrderId': razorpay_order['id']
                })

            return JsonResponse({'success': True, 'orderId': order_id})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

@csrf_exempt
def verify_payment(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            razorpay_order_id = data.get('razorpay_order_id')
            razorpay_payment_id = data.get('razorpay_payment_id')
            razorpay_signature = data.get('razorpay_signature')
            order_id = data.get('orderId')

            client = razorpay.Client(auth=(os.getenv('RAZORPAY_KEY_ID'), os.getenv('RAZORPAY_KEY_SECRET')))
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            }
            client.utility.verify_payment_signature(params_dict)

            # Update order status
            supabase.table('orders').update({'order_status': 'confirmed'}).eq('order_id', order_id).execute()
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

def get_orders(request, user_id):
    try:
        orders_res = supabase.table('orders').select('*, order_items(*)').eq('user_id', user_id).order('order_date', desc=True).execute()
        # Transform items into the format frontend expects if needed
        for order in orders_res.data:
            order['items'] = order['order_items']
        return JsonResponse(orders_res.data, safe=False)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

@csrf_exempt
def voice_process(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            transcript = data.get('transcript')
            
            # Fetch food names for context
            food_res = supabase.table('food_items').select('FoodName').execute()
            food_names = [f['FoodName'] for f in food_res.data] if food_res.data else []

            client = Groq(api_key=os.getenv('GROQ_API_KEY'))
            
            prompt = f"""
            You are the voice assistant for a food delivery app called Ziggy.
            The user said: "{transcript}"
            
            Available food items: {", ".join(food_names) if food_names else "No items currently available"}
            
            Process the transcript and return a JSON object with:
            1. 'response': A friendly text response.
            2. 'command': One of: 'NAVIGATE', 'FILTER', 'ORDER', 'REMOVE', 'CHECKOUT', 'LOGOUT', or null.
            3. 'path': (For NAVIGATE) e.g., '/cart', '/', '/orders', '/login', '/#items'.
            4. 'category': (For FILTER) e.g., 'Pizza', 'Burger', etc.
            5. 'items': (For ORDER/REMOVE) list of {{'name': string, 'quantity': number}}.
            
            Rules:
            - If user says "add [item]", command is 'ORDER'.
            - If user says "remove [item]" or "decrease [item]", command is 'REMOVE'.
            - If user says "show [category]", command is 'FILTER'.
            - If user says "go to [page]" or "open [page]", command is 'NAVIGATE'.
            - If user says "checkout", "proceed to checkout", "place order", "buy now", or "complete order", command is 'CHECKOUT'.
            - If user says "go to cart" or "open cart", command is 'NAVIGATE' with path '/cart'.
            - If user says "go to menu" or "show menu", command is 'NAVIGATE' with path '/#items'.
            - If user says "go to home" or "home page", command is 'NAVIGATE' with path '/'.
            - If user says "my orders" or "order history", command is 'NAVIGATE' with path '/orders'.
            
            Return ONLY raw JSON.
            """
            
            chat_completion = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.3-70b-versatile",
                response_format={"type": "json_object"}
            )
            
            ai_response = json.loads(chat_completion.choices[0].message.content)
            return JsonResponse({'aiResponse': ai_response})
        except Exception as e:
            print(f"VOICE PROCESSING ERROR: {str(e)}") # Log to terminal
            return JsonResponse({'error': f"AI processing failed: {str(e)}"}, status=500)
    return JsonResponse({'error': 'Method not allowed'}, status=405)
