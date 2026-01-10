def generate_mail_content(name, table_rows_html):
    html_template = f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial, sans-serif; color: #333; line-height: 1.6; }}
            .container {{ width: 80%; margin: 20px auto; border: 1px solid #ddd; padding: 20px; border-radius: 8px; }}
            .header {{ background-color: #ff4b4b; color: white; padding: 10px; text-align: center; border-radius: 5px 5px 0 0; }}
            table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #f2f2f2; font-weight: bold; }}
            .footer {{ font-size: 0.9em; color: #777; margin-top: 20px; border-top: 1px solid #eee; padding-top: 10px; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>Aufforderung zur Rollen-Einwertung</h2>
            </div>
            <p>Hallo {name},</p>
            <p>im Rahmen unseres aktuellen Compliance-Audits wurden Rollen in Ihrem Verantwortungsbereich identifiziert, für die noch keine <b>SoD-Einwertung</b> (Segregation of Duties) vorliegt.</p>

            <p>Bitte prüfen Sie die folgenden Einträge und nehmen Sie die Einwertung zeitnah vor:</p>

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

            <p>Nach erfolgter Einwertung geben Sie uns bitte eine kurze Rückmeldung auf diese Mail.</p>

            <div class="footer">
                <p>Dies ist eine automatisch vorbereitete Nachricht aus dem Compliance-Tool.<br>
                Bei Fragen wenden Sie sich bitte an das Gruppenpostfach: <i>compliance-team@firma.de</i></p>
            </div>
        </div>
    </body>
    </html>
    """
    return html_template