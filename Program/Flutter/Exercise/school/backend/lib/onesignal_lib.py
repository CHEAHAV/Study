import requests
import os
import json
import uuid
from api.notification.models import TBL_NOTIFICATION, TBL_USER_NOTIFICATION
from api.notification.models import *
from core.db 				import db
import lib.datalib 				as datalib

class Notification(object):

	__title__ = "Notify"
	__version__ = "V1"

	def post_notify(self, from_user:str="SYSTEM", to_user:list=[], one_signal_content:dict={}, auto_commit=True) ->tuple:
		"""
			- function to push one signal
		
		Args:
			from_user (str): # UserID who send notification
			to_user (list) # List user that received notification
			one_signal_content(dict) # content to send with onesignal

		Returns:
			tuple: True & False, Message

		Example:

			one_signal_content =  {
				"user_id"        : ["SAROEUN"], 
				"mode"          : "include_external_user_ids",
				"screen"        : "Profile",
				"action"        : "popup",
				"global_id"      : "AP001",
				"app_name"       : "apply_job",
				"path"          : "/v1/m/apply-job-application",
				"title"         : "Apply Job Application.",
				"body"          : "A user has been applied job application.",
			}


			status, message = self.postNotify(from_user="SYSTEM",to_user=["SAROEUN"], one_signal_content=one_signal_content)
		
		"""
		status, message = False, ""
		data = dict()

		# Check to insert push one signal
		if one_signal_content:
			status, message = self.push_one_signal(content = one_signal_content)
			if status:
				module = one_signal_content.get("app_name", "")
				notify_data={
							  'image':one_signal_content.get('image'),
							  'title':one_signal_content.get('title'),
							  'description':one_signal_content.get('body')
							}
				data.update(dict(module=module, notify_data=notify_data))

			else:
				return False, message

		data.update(dict(list_user=to_user))
		self.insert_notification(**data)
		if auto_commit:
			db.commit()

		return status, message

	def insert_notification(self, module:str='', list_user:list=[], notify_data:dict={}, auto_commit=False)->bool:
		
		audit_data = datalib.get_auditrial()
		id = str(uuid.uuid4())

		# notification data
		notification_data = {
						'id': id,
						'module_id': module,
						'data': notify_data,
					  }
		notification_data.update(audit_data)
		notify_obj = TBL_NOTIFICATION(**notification_data)
		db.add(notify_obj)

		# Insert for user notification
		list_user = [list_user] if not isinstance(list_user, list) else list_user
		for user in list_user:
			data_user = {
				'user_id': user,
				'notification_id': id
			  }
			data_user.update(audit_data)
			user_notify = TBL_USER_NOTIFICATION(**data_user)
			db.add(user_notify)

		if auto_commit:
			db.commit()
		return True
	
	def push_one_signal(self, content:dict={}) ->tuple:
		"""
			- function to push notification to one signal
			- insert data into ONE_SIGNAL_NOTIFICATION
		
		Args:
			content (dict): Template for send notification
		
		Returns:
			tuple: True & False, Message
			
		"""

		data = dict()
		pay_load =dict()

		title       = content.get("title", "")
		sub_title   = content.get("sub_title", "")
		body        = content.get("body", "")
		screen      = content.get("screen", "")
		action      = content.get("action", "")
		url         = content.get("url", "")    
		button      = content.get("button", [])
		mode        = content.get("mode", "")
		sender_user_id= content.get("user_id", [])
		detail      = content.get("detail", {})
		ios_badge_type    = content.get("ios_badge_type", "")
		ios_badge_count   = content.get("ios_badge_count", 0)
		data.update({'screen': screen,
					 'action': action,
					 "url": url,
					 "data": detail})

		pay_load.update({
			"headings": {
				"en": title
			},
			"subtitle": {
				"en": sub_title
			},
			"contents": {
				"en": body
			},
			"data"      : data,
			"buttons"   : button,
			"ios_badgeType": ios_badge_type, 
			"ios_badgeCount": ios_badge_count,
			mode        : sender_user_id,
		})

		status, message = self.notify_one_signal(pay_load = pay_load)
		if status:
			# insert_one_signal_notification
			return True, "Notification has been sent."

		return False, message

	def notify_one_signal(self, mode: str='', mode_id: list=[], message: str='', pay_load: dict={}) -> dict:
		"""to push notification to one signal
		
		Args:
			mode (str): to send to one signal by:
						- segment = include_segments
						- player = include_player_ids
						- userid = include_external_user_ids
			UserID (list): User ID for send notification from one signal
			message (str): message will send notification to user
		
		Returns:
			dict: result of one signal after response

		Example:
			Push to chanel Active user and subscribed user
			pay_load = { "app_id": "c9d3dbce-388f-45cc-8c0b-a41b102fc4a9",
						"included_segments": ["Subscribed Users","Active Users"],
						"contents": {"en": "test post one signal"}
					}

			#Push notification by device use player id
			pay_load = {"app_id": "c9d3dbce-388f-45cc-8c0b-a41b102fc4a9",
					   "include_player_ids": ["1ad7ea12-69ff-11ec-b3c6-d2da9938ab5a","33af0210-62f6-11ec-84b7-a2b1294566a1"],
					   "contents": {"en": "test post one signal"}}

			#Push notification by device using external user id
			pay_load = {"app_id": "c9d3dbce-388f-45cc-8c0b-a41b102fc4a9",
					   "include_external_user_ids": ["SYSTEM","SAROEUN"],
					   "contents": {"en": "test post one signal"}}
		"""
		signal_url = os.getenv("ONE_SIGNAL_URL","")
		signal_app_id = os.getenv("ONE_SIGNAL_APP_ID","")
		signal_token = os.getenv("ONE_SIGNAL_TOKEN","")
		
		header = {"Content-Type": "application/json; charset=utf-8", "Authorization": signal_token}
		pay_load_data = {"app_id": signal_app_id}
		if pay_load:
			pay_load_data.update(pay_load)

		else:
			user_list = mode_id.split() if mode_id.find(',') == -1 else mode_id.split(',')
			pay_load_data.update({ "contents": {"en": message}, mode: user_list })

		result = requests.post(signal_url, headers=header, data=json.dumps(pay_load_data))
		if result.status_code == 200:
			return True, result.text
		else:
			return False, f"Failded status code {result.status_code} with error {result.content}"
