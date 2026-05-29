import os, requests, json

def send_sms(PhoneNumber, Content):
  PrivateKey = os.getenv('PLASGATE_PRIVATE_KEY')
  Secret  = os.getenv('PLASGATE_SECRET')
  Sender  = os.getenv('PLASGATE_SENDER')
  url     = "https://cloudapi.plasgate.com/rest/send?private_key=%s"%PrivateKey
  headers = {
      "X-Secret": Secret,
      "Content-Type": "application/json",
  }

  data = {
      "sender": Sender,
      "to": PhoneNumber,
      "content": Content,
  }
  response = requests.post(url, headers=headers, data=json.dumps(data))
  print(response.text,response.status_code)
  if response.status_code == 200:
    return True, "SMS sent successfully"

  else:
    send_sms_by_http(PhoneNumber, Content)
    return False, "Error sending SMS: {}".format(response.status_code)

def send_sms_by_http(PhoneNumber, Content):

  url = "https://cloudapi.plasgate.com/api/send"

  payload={'to': PhoneNumber,
    'sender': os.getenv('PLASGATE_SENDER'),
    'content': Content,
    'username': os.getenv('PLASGATE_USER'),
    'password': os.getenv('PLASGATE_PASS')
  }
  
  response = requests.post(url, data=payload)

  print(response.text)

def send_otp(phone_number, otp):
    sms = f"""
          ស្វាគមន៍មកកាន់កម្មវិធី TalentEdge!
          លេខកូដបញ្ជាក់ក្នុងការចូលប្រើប្រាស់គឺ {otp} ។ សូមអរគុណ

          talentedge.app #{otp}
          """.strip()
    send_sms(phone_number, sms)
