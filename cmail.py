import smtplib
from email.message import EmailMessage
def send_mail(to,subject,body):
    server=smtplib.SMTP_SSL('smtp.gmail.com',465)
    server.login('mahesh.vadladi201@gmail.com','xyem ituw qpys rooi')
    msg=EmailMessage()
    msg['FROM']='mahesh.vadladi201@gmail.com'
    msg['SUBJECT']=subject
    msg['TO']=to
    msg.set_content(body)
    server.send_message(msg)
    print('mail sent')
    server.close