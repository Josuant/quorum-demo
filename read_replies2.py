import imaplib, email
from email.header import decode_header

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
USER="alvarez.nava.antonio@gmail.com"

mail=imaplib.IMAP4_SSL("imap.gmail.com",993)
mail.login(USER, APP_PASS)
mail.select("INBOX")

# buscar correos de Antonio con [PRUEBA] y Re:
st, msgs = mail.search(None, 'SUBJECT "PRUEBA"')
ids=msgs[0].split()
print("correos con 'PRUEBA' en asunto:", len(ids))

for num in ids:
    st, msgdata = mail.fetch(num, "(RFC822)")
    msg = email.message_from_bytes(msgdata[0][1])
    subj = str(msg.get("Subject"))
    # solo los Re:
    if "Re:" not in subj: continue
    subj_dec = str(decode_header(subj)[0][0]) if decode_header(subj) else subj
    print("="*50)
    print("ASUNTO:", subj_dec[:90])
    print("DE:", msg.get("From"))
    print("--- contenido completo ---")
    def walk_parts(part, indent=""):
        ct=part.get_content_type()
        fn=part.get_filename()
        if ct=="text/plain":
            try:
                b=part.get_payload(decode=True)
                if b:
                    txt=b.decode("utf-8",errors="ignore")
                    print(indent+"[TEXT]\n"+txt.strip()[:800])
            except Exception as e:
                print(indent+"ERR text:",e)
        elif ct=="text/html":
            try:
                b=part.get_payload(decode=True)
                if b:
                    print(indent+"[HTML len "+str(len(b))+"]")
            except: pass
        if part.is_multipart():
            for sub in part.get_payload():
                walk_parts(sub, indent+"  ")
    if msg.is_multipart():
        walk_parts(msg)
    else:
        print("[simple]\n", str(msg.get_payload())[:800])
mail.logout()