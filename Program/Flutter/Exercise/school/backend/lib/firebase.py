import time
import uuid
import json
import os

import firebase_admin
from datetime import datetime
from abc import ABC, abstractmethod
from firebase_admin import credentials, messaging
from firebase_admin.exceptions import FirebaseError
from core.logger import logger
from lib import datalib
from config import settings
from api.notification.models import TBL_NOTIFICATION, TBL_USER_NOTIFICATION
from api.user.models import TBL_USER

# --- Base Class (Keep as is) ---
class BaseNotificationService(ABC):
    @abstractmethod
    def send_notifications(self, user_ids: list, title: str, body: str, module: str = "", data=None):
        raise NotImplementedError("This method should be overridden by subclasses.")

    @abstractmethod
    def _get_db(self):
        pass

    def insert_notification(
        self,
        branch_id: str,
        company_id: str,
        module: str = "",
        user_ids: list = [],
        notify_data: dict = {},
        notify_type: str = None,
        auto_commit=False,
    ) -> bool:
        # NOTE: This method is standard and should remain as is.
        id = str(uuid.uuid4())
        db = self._get_db()

        # notification data
        notification_data = {
            "id": id,
            "module_id": module,
            "data": notify_data,
            "notify_type": notify_type,
            "branch_id": branch_id,
            "company_id": company_id,
        }
        notify_obj = TBL_NOTIFICATION(**notification_data)
        db.add(notify_obj)

        # Insert for user notification
        user_ids = [user_ids] if not isinstance(user_ids, list) else user_ids
        for user in user_ids:
            data_user = {
                "user_id": user,
                "notification_id": id,
                "branch_id": branch_id,
                "company_id": company_id,
                "re_created_at": datetime.now(),
            }
            user_notify = TBL_USER_NOTIFICATION(**data_user)
            db.add(user_notify)

        if auto_commit:
            db.commit()
        return True

# --- Firebase Implementation (Your Final Version) ---
class FirebaseNotification(BaseNotificationService):
    def __init__(self, db_session):
        self.db = db_session
        self.__init_config()

    def __init_config(self):
        try:
            if not settings.FIREBASE_CREDENTIAL_PATH:
                logger.error(
                    "FIREBASE_CREDENTIAL_PATH is not set in environment variables."
                )
                return

            logger.info(
                f"Initializing Firebase credentials from {settings.FIREBASE_CREDENTIAL_PATH}"
            )

            # Check if Firebase app is already initialized to avoid duplicate initialization
            if not firebase_admin._apps:
                cred = credentials.Certificate(settings.FIREBASE_CREDENTIAL_PATH)
                firebase_admin.initialize_app(cred)
        except Exception as e:
            # Reraise as FirebaseError to ensure consistency
            logger.exception("Failed to initialize Firebase credentials")
            raise RuntimeError(f"Firebase initialization failed: {e}")

    def _get_db(self):
        return self.db

    # ... _get_user_fcm_tokens method (omitted for brevity, keep the original) ...
    def _get_user_fcm_tokens(self, user_ids):
        """Retrieve FCM tokens for given user IDs or employee IDs from database"""
        try:
            db = self._get_db()

            fcm_tokens = (
                db.query(TBL_USER.fcm_token)
                .filter(TBL_USER.id.in_(user_ids) | TBL_USER.employee_id.in_(user_ids))
                .filter(TBL_USER.fcm_token.isnot(None))
                .distinct()
                .all()
            )
            return [token[0] for token in fcm_tokens]
        except Exception as e:
            logger.error(f"Error getting FCM tokens: {e}")
            return []
    # ... End of _get_user_fcm_tokens ...

    def get_icon_path(self, type): 
        return f"{os.getenv('APP_URL', '')}/static/images/default/{type}.svg"

    def send_notifications(
        self,
        company_id: str,
        branch_id: str,
        user_ids: list,
        title: str,
        body: str,
        module: str = "",
        notify_type: str = None,
        data=None,
        notification_type: str = "default"
    ):
        """Send notification to multiple users using Admin SDK (Hybrid Payload)"""
        try:
            logger.info(f"Sending notifications to users: {user_ids}")
            if not user_ids:
                logger.warning("No user IDs provided for sending notifications")
                return False

            tokens = self._get_user_fcm_tokens(user_ids)
            if not tokens:
                logger.error("No FCM tokens found for the provided user IDs")
                return False

            # --- 1. Prepare Data Payload (Used by Flutter Foreground Handler) ---
            payload_data = {}
            # Ensure custom data (like title/body/id) is included for the Flutter handler
            payload_data["title"] = title
            payload_data["body"] = body

            data['icon'] = self.get_icon_path(notification_type.lower())

            # Add any extra custom data
            if data:
                for key, value in data.items():
                    try:
                        payload_data[str(key)] = (
                            value if isinstance(value, str) else json.dumps(value)
                        )
                    except (TypeError, ValueError):
                        payload_data[str(key)] = str(value)

            # --- 2. Build Notification Blocks (Hybrid Payload) ---
            # Global Notification Block (For Native Background/Killed Display)
            notification_kwargs = {"title": title, "body": body}
            # The image_url logic from your senior's code is kept
            app_url = os.getenv("APP_URL")
            image_url = None
            if app_url:
                image_candidate = (
                    f"{app_url.rstrip('/')}/static/images/default/MLVT.svg"
                )
                if image_candidate.startswith("http"):
                    image_url = image_candidate
            if image_url:
                notification_kwargs["image"] = image_url

            # Android Configuration
            android_config = messaging.AndroidConfig(
                priority="high",
                notification=messaging.AndroidNotification(
                    title=title,
                    body=body,
                    sound="default",
                    image=image_url,
                ),
            )

            # APNs Configuration (Simplified to rely on global notification block)
            apns_config = messaging.APNSConfig(
                headers={"apns-priority": "10"}, # High priority
                payload=messaging.APNSPayload(
                    aps=messaging.Aps(
                        sound="default",
                        # The 'alert' field is automatically populated by the global notification block
                    )
                ),
            )
            
            # --- 3. Create and Send Message ---
            message = messaging.MulticastMessage(
                # GLOBAL NOTIFICATION: Displayed natively in Background/Killed states
                notification=messaging.Notification(**notification_kwargs), 
                # DATA: Used by Flutter's onMessage.listen() in Foreground
                data=payload_data, 
                android=android_config,
                apns=apns_config,
                tokens=tokens,
            )

            response = messaging.send_each_for_multicast(message)

            time.sleep(0.3) 

            # Log and Database Insertion Logic (kept as is)
            logger.info(f"Successfully sent {response.success_count} notifications")
            if response.failure_count > 0:
                responses = response.responses
                for idx, resp in enumerate(responses):
                    if not resp.success:
                        logger.warning(
                            f"Failed to send to token {tokens[idx]}: {resp.exception}"
                        )

            has_success = response.success_count > 0
            if has_success:
                self.insert_notification(
                    module=module,
                    user_ids=user_ids,
                    notify_data={
                        "title": title,
                        "body": body,
                        "data": data or {},
                        "icon": self.get_icon_path(notification_type.lower()),
                        "status": "Sent",
                    },
                    notify_type=notify_type,
                    auto_commit=True,
                    branch_id=branch_id, 
                    company_id=company_id,
                )

            return has_success

        except FirebaseError as e:
            logger.error(f"Firebase error sending bulk notification: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error sending bulk notification: {e}")
            return False