def generate_mail_content(name, table_rows_html):
    html_template = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; color: #333; line-height: 1.6; }}
            .container {{ width: 80%; margin: 20px auto; border: 1px solid #ddd; padding: 20px; border-radius: 8px; }}
            /* Header in Orange/Rot als Hinweis auf Deaktivierung */
            .header {{ background-color: #d9534f; color: white; padding: 10px; text-align: center; border-radius: 5px 5px 0 0; }}
            table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #f2f2f2; font-weight: bold; }}
            .footer {{ font-size: 0.9em; color: #777; margin-top: 20px; border-top: 1px solid #eee; padding-top: 10px; }}
            .warning {{ color: #d9534f; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>Ankündigung zur Rollen-Löschung / Deaktivierung</h2>
            </div>
            <p>Hallo {name},</p>
            <p>im Rahmen der regelmäßigen <b>Systembereinigung</b> wurden in Ihrem Verantwortungsbereich Rollen identifiziert, die seit längerer Zeit ungenutzt sind oder zur Löschung vorgemerkt wurden.</p>

            <p class="warning">Bitte prüfen Sie die folgende Liste. Sofern kein Widerspruch erfolgt, werden diese Rollen zeitnah deaktiviert:</p>

            <table>
                <thead>
                    <tr>
                        <th>ICTO-ID</th>
                        <th>Rollenname / Artikel</th>
                    </tr>
                </thead>
                <tbody>
                    {table_rows_html}
                </tbody>
            </table>

            <p>Sollten diese Rollen weiterhin zwingend benötigt werden, antworten Sie bitte direkt auf diese E-Mail mit einer kurzen Begründung.</p>

            <div class="footer">
                <p>Dies ist eine automatisch generierte Benachrichtigung aus dem Berechtigungs-Management.<br>
                Bei Rückfragen wenden Sie sich bitte an: <i>iam-support@firma.de</i></p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_template