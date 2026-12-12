'''
23. Notification System

Abstract:

Notification

Derived:

EmailNotification
SMSNotification
PushNotification

'''
from abc import ABC,abstractmethod
class NotificationSystem(ABC):
    @abstractmethod
    def notification(self):
        pass
class EmailNotification(NotificationSystem):
    def notification(self,message):
        print(f"Email notification : {message}")
class PushNotification(NotificationSystem):
    def notification(self,message):
        print(f"push notification : {message}")
class SMSNotification(NotificationSystem):
    def notification(self,message):
        print(f" SMS Notification  : {message}")
sms=SMSNotification()
sms.notification("your otp is 1234")
push=PushNotification()
push.notification("your otp is 1234")
email=EmailNotification()
email.notification("your otp is 1234")