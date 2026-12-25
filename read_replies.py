import imaplib, email

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
USER="alvarez.nava.antonio@gmail.com"

mail=imaplib.IMAP4_SSL("imap.gmail.com",993)
mail.login(USER, APP_PASS)
mail.select("INBOX")

# buscar las 2 respuestas (Re:) recientes
st, msgs = mail.search(None, 'SUBJECT "Re:"')
ids=msgs[0].split()
print("correos con Re: en asunto:", len(ids))
# revisar los ultimos
for num in ids[-4:]:
    st, msgdata = mail.fetch(num, "(RFC822)")
    msg = email.message_from_bytes(msgdata[0][1])
    subj = str(msg.get("Subject"))
    # cuerpo
    body=""
    if msg.is_multipart():
        for part in msg.walk():
            ct=part.get_content_type()
            if ct=="text/plain":
                try:
                    body=part.get_payload(decode=True).decode("utf-8",errors="ignore")
                except: pass
                break
    else:
        try: body=msg.get_payload(decode=True).decode("utf-8",errors="ignore")
        except: pass
    print("="*40)
    print("DE:", msg.get("From"))
    print("ASUNTO:", subj[:70])
    print("FECHA:", msg.get("Date"))
    print("CUERPO:", (body or "")[:400].strip())
mail.logout()