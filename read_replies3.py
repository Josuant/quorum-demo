import imaplib, email, re, html as htmllib

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
USER="alvarez.nava.antonio@gmail.com"

mail=imaplib.IMAP4_SSL("imap.gmail.com",993)
mail.login(USER, APP_PASS)
mail.select("INBOX")

st, msgs = mail.search(None, 'SUBJECT "PRUEBA"')
ids=msgs[0].split()

def html_to_text(html):
    # quitar estilos/scripts
    html=re.sub(r'<style.*?</style>','',html,flags=re.S)
    html=re.sub(r'<script.*?</script>','',html,flags=re.S)
    # separar por bloques
    html=html.replace('<br>','\n').replace('<br/>','\n').replace('</p>','\n').replace('</div>','\n').replace('</tr>','\n')
    txt=re.sub(r'<[^>]+>',' ',html)
    txt=htmllib.unescape(txt)
    txt=re.sub(r'[ \t]+',' ',txt)
    txt=re.sub(r'\n\s*\n+','\n\n',txt)
    return txt.strip()

for num in ids:
    st, msgdata = mail.fetch(num, "(RFC822)")
    msg = email.message_from_bytes(msgdata[0][1])
    subj = str(msg.get("Subject"))
    if "Re:" not in subj: continue
    def get_html(part):
        if part.get_content_type()=="text/html":
            try:
                b=part.get_payload(decode=True)
                return b.decode("utf-8",errors="ignore") if b else ""
            except: return ""
        if part.is_multipart():
            for s in part.get_payload():
                r=get_html(s)
                if r: return r
        return ""
    html=get_html(msg)
    print("="*50)
    print(html_to_text(html)[:900])
mail.logout()