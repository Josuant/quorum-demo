import imaplib, email

APP_PASS="sozg kazg owbw ejxz".replace(" ","")
USER="alvarez.nava.antonio@gmail.com"

mail=imaplib.IMAP4_SSL("imap.gmail.com",993)
mail.login(USER, APP_PASS)
mail.select("INBOX")

for kw in ["Quorum","Investigué","IEPS"]:
    try:
        st, dt = mail.search(None, f'SUBJECT "{kw}"')
        print(f"SUBJECT '{kw}' -> {st} {len(dt[0].split())} resultados")
    except Exception as e:
        print(f"ERR '{kw}':", str(e)[:60])

st, msgs = mail.search(None, "ALL")
all_ids = msgs[0].split()
print("\ntotal en inbox:", len(all_ids))
print("=== últimos 10 correos ===")
for num in all_ids[-10:]:
    st, msgdata = mail.fetch(num, "(RFC822.HEADER)")
    msg = email.message_from_bytes(msgdata[0][1])
    subj = str(msg.get("Subject"))
    frm = str(msg.get("From"))
    date = str(msg.get("Date"))
    print(f"  - [{subj[:48]}] | {frm[:30]} | {date[5:25]}")
mail.logout()