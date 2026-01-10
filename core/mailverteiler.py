import smtplib
import ssl

SMTP_SERVER = 'smtp-mail.outlook.com'
SMTP_PORT = 587
SENDER = ''
PASSWORT = ''
RECIPIENT = ''

# GEHT NICHT AMK

def send_email():

        context = ssl.create_default_context()

        try:
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as mail_server:
                mail_server.starttls(context=context)
                mail_server.login(SENDER,PASSWORT)

                message = "Subject: Test-E-Mail\n\nHallo, dies ist der Inhalt."

                mail_server.sendmail(SENDER,RECIPIENT,message)

                print('Email wurde versendet')

        except Exception as e:
            print(F"Fehler beim Versenden der Email: {e}")

send_email()
