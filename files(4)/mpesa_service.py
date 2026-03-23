"""
M-Pesa Payment Service
Handles both sandbox simulation and real Safaricom Daraja API integration
"""

import os
import json
import requests
from datetime import datetime
import base64
from dotenv import load_dotenv

load_dotenv()

class MPesaService:
    """
    M-Pesa Service for Safaricom Daraja API Integration
    Supports both Sandbox and Production modes
    """
    
    # Configuration
    CONSUMER_KEY = os.environ.get('MPESA_CONSUMER_KEY', 'sandbox-consumer-key')
    CONSUMER_SECRET = os.environ.get('MPESA_CONSUMER_SECRET', 'sandbox-consumer-secret')
    BUSINESS_SHORTCODE = os.environ.get('MPESA_BUSINESS_SHORTCODE', '174379')
    PASSKEY = os.environ.get('MPESA_PASSKEY', 'bfb279f9aa9bdbcf158e97dd71a467cd2e0ff47d83249d1b2e08987c1d82f7d9')
    ENVIRONMENT = os.environ.get('ENVIRONMENT', 'sandbox')
    CALLBACK_URL = os.environ.get('MPESA_CALLBACK_URL', 'https://yourdomain.com/api/payments/mpesa/callback')
    
    # API Endpoints
    SANDBOX_AUTH_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    PRODUCTION_AUTH_URL = "https://api.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    
    SANDBOX_STK_URL = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    PRODUCTION_STK_URL = "https://api.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    
    SANDBOX_QUERY_URL = "https://sandbox.safaricom.co.ke/mpesa/stkpushquery/v1/query"
    PRODUCTION_QUERY_URL = "https://api.safaricom.co.ke/mpesa/stkpushquery/v1/query"
    
    @classmethod
    def is_sandbox(cls):
        """Check if running in sandbox mode"""
        return cls.ENVIRONMENT.lower() == 'sandbox'
    
    @classmethod
    def get_auth_token(cls):
        """
        Get OAuth token from Safaricom
        Returns: (token: str, error: str or None)
        """
        try:
            auth_url = cls.SANDBOX_AUTH_URL if cls.is_sandbox() else cls.PRODUCTION_AUTH_URL
            
            auth_string = f"{cls.CONSUMER_KEY}:{cls.CONSUMER_SECRET}"
            auth_encoded = base64.b64encode(auth_string.encode()).decode()
            
            headers = {
                "Authorization": f"Basic {auth_encoded}",
                "Content-Type": "application/json"
            }
            
            response = requests.get(auth_url, headers=headers, timeout=10)
            
            if response.status_code == 200:
                access_token = response.json().get('access_token')
                return access_token, None
            else:
                return None, f"Failed to get token: {response.status_code}"
                
        except Exception as e:
            return None, f"Token error: {str(e)}"
    
    @classmethod
    def generate_password(cls, timestamp):
        """
        Generate M-Pesa password
        Password = base64(BusinessShortCode + Passkey + Timestamp)
        """
        password_string = f"{cls.BUSINESS_SHORTCODE}{cls.PASSKEY}{timestamp}"
        encoded = base64.b64encode(password_string.encode()).decode()
        return encoded
    
    @classmethod
    def initiate_stk_push(cls, phone, amount, account_ref="DukaSmartPOS", description="POS Payment"):
        """
        Initiate STK Push for M-Pesa payment
        
        Args:
            phone (str): Customer phone number (e.g., "254712345678")
            amount (int): Amount in KES
            account_ref (str): Account reference
            description (str): Transaction description
            
        Returns:
            {
                "success": bool,
                "checkout_request_id": str,
                "message": str,
                "error": str (if failed)
            }
        """
        
        # Normalize phone number
        phone = str(phone).replace("+", "").replace(" ", "")
        if phone.startswith("0"):
            phone = "254" + phone[1:]
        
        # Validate phone format
        if not phone.startswith("254") or len(phone) != 12:
            return {
                "success": False,
                "error": f"Invalid phone number format: {phone}. Use 254XXXXXXXXX"
            }
        
        try:
            # Get auth token
            token, token_error = cls.get_auth_token()
            if token_error:
                return {
                    "success": False,
                    "error": token_error
                }
            
            # Generate timestamp and password
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            password = cls.generate_password(timestamp)
            
            # Prepare request payload
            stk_url = cls.SANDBOX_STK_URL if cls.is_sandbox() else cls.PRODUCTION_STK_URL
            
            payload = {
                "BusinessShortCode": cls.BUSINESS_SHORTCODE,
                "Password": password,
                "Timestamp": timestamp,
                "TransactionType": "CustomerPayBillOnline",
                "Amount": amount,
                "PartyA": phone,
                "PartyB": cls.BUSINESS_SHORTCODE,
                "PhoneNumber": phone,
                "CallBackURL": cls.CALLBACK_URL,
                "AccountReference": account_ref,
                "TransactionDesc": description
            }
            
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            
            # Send request
            response = requests.post(stk_url, json=payload, headers=headers, timeout=10)
            
            if response.status_code == 200:
                response_data = response.json()
                
                if response_data.get("ResponseCode") == "0":
                    return {
                        "success": True,
                        "checkout_request_id": response_data.get("CheckoutRequestID"),
                        "message": response_data.get("ResponseDescription", "STK Push sent successfully"),
                        "response_code": response_data.get("ResponseCode")
                    }
                else:
                    return {
                        "success": False,
                        "error": response_data.get("ResponseDescription", "STK Push failed"),
                        "response_code": response_data.get("ResponseCode")
                    }
            else:
                return {
                    "success": False,
                    "error": f"Request failed: {response.status_code}",
                    "details": response.text
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"STK Push error: {str(e)}"
            }
    
    @classmethod
    def query_transaction_status(cls, checkout_request_id):
        """
        Query transaction status
        
        Args:
            checkout_request_id (str): The checkout request ID from STK push
            
        Returns:
            {
                "success": bool,
                "status": str,
                "amount": int,
                "mpesa_ref": str
            }
        """
        try:
            # Get auth token
            token, token_error = cls.get_auth_token()
            if token_error:
                return {"success": False, "error": token_error}
            
            # Generate timestamp and password
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            password = cls.generate_password(timestamp)
            
            # Prepare request
            query_url = cls.SANDBOX_QUERY_URL if cls.is_sandbox() else cls.PRODUCTION_QUERY_URL
            
            payload = {
                "BusinessShortCode": cls.BUSINESS_SHORTCODE,
                "Password": password,
                "Timestamp": timestamp,
                "CheckoutRequestID": checkout_request_id
            }
            
            headers = {
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(query_url, json=payload, headers=headers, timeout=10)
            
            if response.status_code == 200:
                response_data = response.json()
                
                if response_data.get("ResponseCode") == "0":
                    return {
                        "success": True,
                        "status": "completed",
                        "mpesa_ref": response_data.get("MerchantRequestID"),
                        "message": "Transaction completed"
                    }
                elif response_data.get("ResultCode") == "1032":
                    return {
                        "success": False,
                        "status": "pending",
                        "message": "Still waiting for customer response"
                    }
                else:
                    return {
                        "success": False,
                        "status": "failed",
                        "message": response_data.get("ResponseDescription", "Transaction failed")
                    }
            else:
                return {
                    "success": False,
                    "error": f"Query failed: {response.status_code}"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"Query error: {str(e)}"
            }
    
    @classmethod
    def get_config(cls):
        """Get current M-Pesa configuration"""
        return {
            "environment": cls.ENVIRONMENT,
            "business_shortcode": cls.BUSINESS_SHORTCODE,
            "consumer_key": cls.CONSUMER_KEY[:10] + "..." if len(cls.CONSUMER_KEY) > 10 else "Not set",
            "consumer_secret": cls.CONSUMER_SECRET[:10] + "..." if len(cls.CONSUMER_SECRET) > 10 else "Not set",
            "passkey": cls.PASSKEY[:10] + "..." if len(cls.PASSKEY) > 10 else "Not set",
            "callback_url": cls.CALLBACK_URL,
            "is_sandbox": cls.is_sandbox()
        }


# For backward compatibility with existing code
def simulate_mpesa_payment(phone, amount):
    """
    Simulate M-Pesa payment (for testing without real credentials)
    Returns a fake M-Pesa reference
    """
    import random
    import string
    
    mpesa_ref = "MP" + "".join(random.choices(string.ascii_uppercase + string.digits, k=8))
    
    return {
        "success": True,
        "mpesa_ref": mpesa_ref,
        "message": f"[SIMULATION] Payment of KSh {amount:,} would be sent to {phone}",
        "is_simulated": True
    }
