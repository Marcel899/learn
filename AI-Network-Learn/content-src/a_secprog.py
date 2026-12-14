from common import art, Q
art("encryption","cybersecurity",("flow",["Plaintext \"hello\"","encrypt with key","Ciphertext \"x9#Lq…\"","decrypt with key","Plaintext \"hello\""]),
 code=("python","""# Symmetric encryption with the 'cryptography' package (AES under the hood)
from cryptography.fernet import Fernet

key = Fernet.generate_key()          # keep this secret!
box = Fernet(key)

token = box.encrypt(b"meet at 7pm")
print(token)                         # unreadable ciphertext
print(box.decrypt(token))            # b'meet at 7pm'

# Hashing is NOT encryption – it cannot be reversed
import hashlib
print(hashlib.sha256(b"meet at 7pm").hexdigest())"""),
 related=["https","ssh","authentication","firewalls"],
 en=dict(title="Encryption",term="Encryption",aliases=["encryption","encrypt","encrypted","decrypt","decryption","ciphertext","symmetric encryption","asymmetric encryption","AES"],
 short="Turning readable data into unreadable data that only someone with the right key can turn back.",
 simple="<p>Encryption is a lockbox for data. Anyone can see the box, but only someone with the key can open it. Your messages, passwords on the way to a website and files on your phone are protected this way.</p>",
 internals="""<p><strong>Symmetric encryption</strong> (e.g. AES): the same key locks and unlocks. Very fast – used for the bulk of data. Problem: how do two parties share that key safely?</p>
<p><strong>Asymmetric / public-key cryptography</strong> (e.g. RSA, elliptic curves): a key pair. The public key can be shared with everyone; only the matching private key can decrypt or sign. Slower, so it is used to agree on a symmetric key – exactly what TLS in HTTPS and SSH do.</p>
<p><strong>Hashing</strong> (e.g. SHA-256) is related but different: a one-way fingerprint that cannot be reversed – used for integrity checks and storing passwords.</p>
<p>Security relies on keeping keys secret, not on keeping the algorithm secret.</p>""",
 example="<p>Messenger apps use end-to-end encryption: your phone encrypts each message with a key only your friend’s phone has. Even the company running the servers sees only ciphertext.</p>",
 mis=["<strong>“Hashing is encryption.”</strong> Encryption can be reversed with the key; a hash cannot be reversed at all.",
      "<strong>“Inventing my own algorithm is safer.”</strong> Use well-tested standards – homemade crypto almost always breaks.",
      "<strong>“Encrypted means anonymous.”</strong> Metadata (who, when, how much) is often still visible."],
 quiz=[Q("In symmetric encryption…",["the same key encrypts and decrypts","two different keys are used","no key is needed","data is hashed"],0,"Symmetric = one shared key."),
       Q("Which key may you share publicly?",["The private key","The public key","The AES key","All keys"],1,"Only the public key is meant to be shared.")]),
 de=dict(title="Verschlüsselung",term="Verschlüsselung",aliases=["Verschlüsselung","verschlüsselt","verschlüsselte","verschlüsselten","verschlüsseln","entschlüsseln","Entschlüsselung","Chiffretext","symmetrische Verschlüsselung","asymmetrische Verschlüsselung","AES"],
 short="Lesbare Daten in unlesbare verwandeln, die nur jemand mit dem richtigen Schlüssel zurückverwandeln kann.",
 simple="<p>Verschlüsselung ist wie ein Tresor für Daten. Jeder kann den Tresor sehen, aber nur wer den Schlüssel hat, kann ihn öffnen.</p><p>So sind zum Beispiel deine Chatnachrichten geschützt, dein Passwort auf dem Weg zur Website und die Dateien auf deinem Handy.</p>",
 internals="""<p><strong>Symmetrische Verschlüsselung</strong> (zum Beispiel AES): Derselbe Schlüssel verschließt und öffnet die Daten. Das ist sehr schnell, deshalb wird der Großteil aller Daten so verschlüsselt. Das Problem: Wie bekommen zwei Leute denselben Schlüssel, ohne dass ihn jemand abfängt?</p>
<p><strong>Asymmetrische Verschlüsselung</strong> (Public-Key-Kryptografie, zum Beispiel RSA oder elliptische Kurven) löst dieses Problem mit einem Schlüsselpaar. Den öffentlichen Schlüssel darf jeder kennen. Nur der passende private Schlüssel kann die Daten wieder entschlüsseln oder etwas unterschreiben. Dieses Verfahren ist langsamer. Deshalb vereinbart man damit nur einen gemeinsamen symmetrischen Schlüssel. Genau so arbeiten HTTPS (mit TLS) und SSH.</p>
<p><strong>Hashing</strong> (zum Beispiel SHA-256) ist etwas anderes. Ein Hash ist wie ein Fingerabdruck von Daten. Man kann ihn nicht zurückrechnen. Man nutzt ihn, um zu prüfen, ob Daten verändert wurden, und um Passwörter sicher zu speichern.</p>
<p>Die Sicherheit hängt davon ab, dass die Schlüssel geheim bleiben. Das Verfahren selbst darf ruhig jeder kennen.</p>""",
 example="<p>Messenger nutzen Ende-zu-Ende-Verschlüsselung. Dein Handy verschlüsselt jede Nachricht so, dass nur das Handy deiner Freundin sie wieder lesen kann. Selbst die Firma, der die Server gehören, sieht nur unlesbaren Zeichensalat.</p>",
 mis=["<strong>„Hashing ist auch Verschlüsselung.“</strong> Verschlüsselte Daten kann man mit dem Schlüssel wieder lesbar machen. Einen Hash kann man nicht zurückrechnen.",
      "<strong>„Ein selbst erfundenes Verfahren ist sicherer.“</strong> Nutze bewährte Standards. Selbst gebaute Verschlüsselung wird fast immer geknackt.",
      "<strong>„Verschlüsselt heißt anonym.“</strong> Wer wann mit wem wie viel kommuniziert, ist oft trotzdem sichtbar. Diese Angaben nennt man Metadaten."],
 quiz=[Q("Bei symmetrischer Verschlüsselung …",["ver- und entschlüsselt derselbe Schlüssel","werden zwei verschiedene Schlüssel genutzt","braucht man keinen Schlüssel","werden Daten gehasht"],0,"Symmetrisch = ein gemeinsamer Schlüssel."),
       Q("Welchen Schlüssel darfst du öffentlich teilen?",["Den privaten","Den öffentlichen","Den AES-Schlüssel","Alle"],1,"Nur der öffentliche Schlüssel ist zum Teilen gedacht.")]))

art("authentication","cybersecurity",("flow",["Login: password + 2FA","Server checks password hash","issues session / token","requests carry the token"]),
 code=("python","""# Storing and checking passwords safely (bcrypt hashes with a random salt)
import bcrypt

stored = bcrypt.hashpw(b"correct horse battery staple", bcrypt.gensalt())
print(stored)        # b'$2b$12$…' – this goes into the database, never the password

def login(attempt: bytes) -> bool:
    return bcrypt.checkpw(attempt, stored)

print(login(b"correct horse battery staple"))   # True
print(login(b"123456"))                          # False

# After login, API requests carry a token:
#   Authorization: Bearer eyJhbGciOiJIUzI1NiJ9…   (e.g. a JWT)"""),
 related=["encryption","https","apis","ssh"],
 en=dict(title="Authentication & Authorization",term="Authentication",aliases=["authentication","authenticate","authorization","authorisation","login","logins","2FA","MFA","two-factor authentication","multi-factor authentication"],
 short="Authentication checks who you are; authorization decides what you are allowed to do.",
 simple="<p>At a hotel, showing your ID at reception is <strong>authentication</strong> (“you are Ada”). The key card that opens only room 214 is <strong>authorization</strong> (“Ada may enter 214”). Websites and APIs do the same with passwords, tokens and permissions.</p>",
 internals="""<p><strong>Factors:</strong> something you know (password), have (phone, security key) or are (fingerprint). Combining two is 2FA/MFA.</p>
<p><strong>Passwords</strong> are never stored in plain text – only a slow, salted hash (bcrypt, Argon2). At login the server hashes the attempt and compares.</p>
<p><strong>Staying logged in:</strong> because HTTP is stateless, the server issues a session cookie or an access token (often a JWT) that the client sends with every request in the <code>Authorization</code> header.</p>
<p><strong>Delegation:</strong> OAuth lets you grant an app limited access (“read my calendar”) without giving it your password – used by “Sign in with …” buttons and by MCP servers.</p>
<p>Everything must travel over HTTPS, or tokens can be stolen.</p>""",
 example="<p>You log into a web app with password + a code from your authenticator app. The server returns an access token valid for 1 hour. Your browser attaches it to every API call; the server checks it and your role (“viewer” may read, “admin” may delete).</p>",
 mis=["<strong>“Authentication and authorization are the same.”</strong> Who you are ≠ what you may do.",
      "<strong>“Hashing passwords with SHA-256 is enough.”</strong> Use slow, salted password hashes like bcrypt or Argon2.",
      "<strong>“SMS codes are perfectly safe.”</strong> Better than nothing, but authenticator apps or hardware keys are stronger."],
 quiz=[Q("Checking a user’s identity is called…",["Authorization","Authentication","Encryption","Caching"],1,"Authentication = who are you?"),
       Q("How should passwords be stored?",["In plain text","As slow, salted hashes","Base64-encoded","In the URL"],1,"Store only salted hashes (bcrypt/Argon2).")]),
 de=dict(title="Authentifizierung & Autorisierung",term="Authentifizierung",aliases=["Authentifizierung","authentifizieren","authentifiziert","Autorisierung","Login","Logins","Anmeldung","2FA","MFA","Zwei-Faktor-Authentifizierung"],
 short="Authentifizierung prüft, wer du bist; Autorisierung entscheidet, was du darfst.",
 simple="<p>Stell dir ein Hotel vor. An der Rezeption zeigst du deinen Ausweis. Das ist <strong>Authentifizierung</strong>: Du beweist, wer du bist. Danach bekommst du eine Schlüsselkarte, die nur Zimmer 214 öffnet. Das ist <strong>Autorisierung</strong>: Es wird festgelegt, was du darfst.</p><p>Websites und APIs machen dasselbe, nur mit Passwörtern, Tokens und Berechtigungen.</p>",
 internals="""<p><strong>Anmeldefaktoren:</strong> Du kannst dich mit etwas ausweisen, das du <em>weißt</em> (Passwort), das du <em>hast</em> (Handy, Sicherheitsschlüssel) oder das du <em>bist</em> (Fingerabdruck). Kombiniert man zwei davon, spricht man von Zwei-Faktor-Authentifizierung (2FA).</p>
<p><strong>Passwörter speichern:</strong> Ein Passwort wird nie im Klartext gespeichert. Gespeichert wird nur ein Hash, also ein Fingerabdruck. Dafür nutzt man absichtlich langsame Verfahren mit Salt, zum Beispiel bcrypt oder Argon2. Beim Login wird das eingegebene Passwort genauso gehasht und mit dem gespeicherten Hash verglichen.</p>
<p><strong>Eingeloggt bleiben:</strong> HTTP vergisst dich nach jeder Anfrage. Deshalb gibt dir der Server nach dem Login ein Sitzungs-Cookie oder ein Zugriffstoken, oft ein JWT. Dein Browser schickt es bei jeder weiteren Anfrage mit, meist im <code>Authorization</code>-Header.</p>
<p><strong>Zugriff weitergeben:</strong> Mit OAuth kannst du einer App erlauben, bestimmte Dinge für dich zu tun, zum Beispiel deinen Kalender zu lesen. Dein Passwort bekommt die App dabei nie. So funktionieren Buttons wie „Mit Google anmelden“ und auch die Anmeldung bei MCP-Servern.</p>
<p>All das muss über HTTPS laufen. Sonst können Tokens unterwegs gestohlen werden.</p>""",
 example="<p>Du meldest dich mit deinem Passwort und einem Code aus deiner Authenticator-App an. Der Server gibt dir ein Zugriffstoken, das eine Stunde gültig ist. Dein Browser schickt es bei jedem API-Aufruf mit. Der Server prüft jedes Mal das Token und deine Rolle. Als „Betrachter“ darfst du nur lesen, als „Admin“ auch löschen.</p>",
 mis=["<strong>„Authentifizierung und Autorisierung sind dasselbe.“</strong> Das eine klärt, wer du bist. Das andere klärt, was du darfst.",
      "<strong>„Passwörter mit SHA-256 zu hashen reicht.“</strong> SHA-256 ist zu schnell, Angreifer können damit Milliarden Passwörter pro Sekunde durchprobieren. Nutze langsame Verfahren wie bcrypt oder Argon2.",
      "<strong>„SMS-Codes sind absolut sicher.“</strong> Sie sind besser als nichts. Authenticator-Apps und Hardware-Schlüssel sind aber deutlich sicherer."],
 quiz=[Q("Die Identität eines Nutzers prüfen heißt …",["Autorisierung","Authentifizierung","Verschlüsselung","Caching"],1,"Authentifizierung = Wer bist du?"),
       Q("Wie sollten Passwörter gespeichert werden?",["Im Klartext","Als langsame, gesalzene Hashes","Base64-kodiert","In der URL"],1,"Nur gesalzene Hashes speichern (bcrypt/Argon2).")]))

art("firewalls","cybersecurity",("flow",["Internet traffic","Firewall rules: allow 443 ✓ · deny 3306 ✗","Server"]),
 code=("bash","""# ufw (Uncomplicated Firewall) on Ubuntu
sudo ufw default deny incoming     # block everything coming in…
sudo ufw default allow outgoing    # …but allow the server to reach out
sudo ufw allow 22/tcp              # SSH (better: only from your IP)
sudo ufw allow 443/tcp             # HTTPS
sudo ufw enable
sudo ufw status numbered

# Only allow SSH from one address:
# sudo ufw allow from 198.51.100.7 to any port 22 proto tcp"""),
 related=["vps","ssh","tcp","udp","encryption"],
 en=dict(title="Firewalls",term="Firewall",aliases=["firewall","firewalls","NAT","port forwarding"],
 short="A filter that allows or blocks network traffic according to rules.",
 simple="<p>A firewall is a bouncer at the door of a network or server. It checks every incoming (and outgoing) connection against a list: “HTTPS on port 443? Come in. Database port from the Internet? Not on the list – blocked.”</p>",
 internals="""<p>Rules match on source/destination IP address, port and protocol (TCP or UDP) and decide <em>allow</em> or <em>deny</em>. Rules are checked in order; a good default is “deny all incoming, then allow only what is needed”.</p>
<p><strong>Stateful</strong> firewalls remember connections you started, so replies are allowed back in automatically. Home routers do this together with NAT, which also hides your devices behind one public IP.</p>
<p>Types: host firewalls on the server (<code>ufw</code>, <code>nftables</code>), network firewalls and cloud security groups, and web application firewalls (WAF) that inspect HTTP content.</p>""",
 example="<p>A VPS runs a website and a database. The firewall allows 443 from everywhere, 22 only from the admin’s IP, and blocks the database port completely – so even if the database password leaks, nobody on the Internet can reach it.</p>",
 mis=["<strong>“A firewall makes me fully secure.”</strong> It blocks unwanted connections, but not bugs in apps you do expose.",
      "<strong>“Blocking ping hides my server.”</strong> Port scans still find open services.",
      "<strong>“Docker ports are protected by ufw.”</strong> Docker can bypass ufw rules – bind ports to localhost or configure carefully."],
 quiz=[Q("What is a good default rule for incoming traffic?",["Allow all","Deny all, then allow what’s needed","Allow only UDP","Allow only from DNS"],1,"Default-deny with explicit exceptions is safest."),
       Q("What does a stateful firewall remember?",["Passwords","Connections that were started from inside","DNS records","Tokens"],1,"It tracks connection state so replies are allowed back in.")]),
 de=dict(title="Firewalls",term="Firewall",aliases=["Firewall","Firewalls","NAT","Portweiterleitung"],
 short="Ein Filter, der Netzwerkverkehr nach Regeln erlaubt oder blockiert.",
 simple="<p>Eine Firewall ist wie ein Türsteher vor deinem Server. Sie prüft jede Verbindung anhand einer Liste.</p><p>Eine HTTPS-Verbindung auf Port 443? Darf rein. Jemand aus dem Internet will direkt auf die Datenbank? Steht nicht auf der Liste, wird abgewiesen.</p>",
 internals="""<p>Jede Regel prüft die IP-Adresse von Absender und Ziel, den Port und das Protokoll (TCP oder UDP). Dann entscheidet sie: erlauben oder blockieren. Die Regeln werden der Reihe nach abgearbeitet. Eine gute Grundeinstellung lautet: Erst einmal alles Eingehende blockieren und dann nur gezielt freigeben, was wirklich nötig ist.</p>
<p>Moderne Firewalls merken sich Verbindungen, die du selbst gestartet hast. Die Antworten darauf lassen sie automatisch durch. Man nennt sie zustandsbehaftet (stateful). Dein Router zu Hause macht genau das. Zusätzlich nutzt er NAT, damit alle deine Geräte sich eine einzige öffentliche IP-Adresse teilen.</p>
<p>Es gibt verschiedene Arten von Firewalls:</p>
<ul><li><strong>Host-Firewalls</strong> laufen direkt auf dem Server, zum Beispiel <code>ufw</code> oder <code>nftables</code>.</li>
<li><strong>Netzwerk-Firewalls</strong> und Security Groups in der Cloud schützen ganze Netze.</li>
<li><strong>Web Application Firewalls (WAF)</strong> schauen sich sogar den Inhalt von HTTP-Anfragen an.</li></ul>""",
 example="<p>Auf einem VPS laufen eine Website und eine Datenbank. Die Firewall erlaubt Port 443 für alle Besucher. Port 22 für SSH ist nur von der IP-Adresse der Admin aus erreichbar. Der Port der Datenbank ist komplett gesperrt. Selbst wenn das Datenbank-Passwort irgendwann bekannt wird, kommt niemand aus dem Internet an die Datenbank heran.</p>",
 mis=["<strong>„Mit einer Firewall bin ich komplett sicher.“</strong> Sie blockiert unerwünschte Verbindungen. Fehler in den Apps, die du freigibst, kann sie aber nicht verhindern.",
      "<strong>„Wenn ich Ping blockiere, ist mein Server unsichtbar.“</strong> Ein Portscan findet offene Dienste trotzdem.",
      "<strong>„ufw schützt auch meine Docker-Container.“</strong> Docker kann die Regeln von ufw umgehen. Binde Container-Ports an localhost oder konfiguriere die Firewall sehr sorgfältig."],
 quiz=[Q("Was ist eine gute Grundregel für eingehenden Verkehr?",["Alles erlauben","Alles verweigern, dann Nötiges erlauben","Nur UDP erlauben","Nur von DNS erlauben"],1,"Standardmäßig verweigern mit expliziten Ausnahmen ist am sichersten."),
       Q("Was merkt sich eine zustandsbehaftete Firewall?",["Passwörter","Von innen gestartete Verbindungen","DNS-Einträge","Tokens"],1,"Sie verfolgt Verbindungen, damit Antworten zurückdürfen.")]))

art("python","programming",("flow",["app.py (source)","Python interpreter","bytecode","result"]),
 code=("python","""# Read JSON, filter, and print – a typical small Python task
import json

data = json.loads('''[
  {"name": "Ada",   "role": "admin",  "logins": 42},
  {"name": "Linus", "role": "viewer", "logins": 7}
]''')

admins = [u["name"] for u in data if u["role"] == "admin"]
total = sum(u["logins"] for u in data)

def greet(name: str) -> str:
    return f"Hello, {name}!"

print(admins, total)       # ['Ada'] 49
print(greet("Ada"))"""),
 related=["json","sql","apis","docker"],
 en=dict(title="Python",term="Python",aliases=["Python","pip"],
 short="A readable, general-purpose programming language – the main language of AI and automation.",
 simple="<p>Python reads almost like English, so beginners learn it quickly – yet it powers AI research, web servers, data analysis and countless automation scripts. Most AI libraries and LLM SDKs are written for Python first.</p>",
 internals="""<p>Python is <strong>interpreted</strong>: the interpreter compiles your <code>.py</code> file to bytecode and executes it line by line – no separate build step. It is <strong>dynamically typed</strong> (types are checked at run time; optional type hints help tools catch mistakes).</p>
<p>Indentation defines code blocks. Core data types: <code>list</code>, <code>dict</code>, <code>str</code>, <code>int</code>. Packages are installed with <code>pip</code> from PyPI, ideally inside a virtual environment.</p>
<p>Pure Python is relatively slow, but heavy work runs in libraries written in C/C++/CUDA (NumPy, PyTorch) – which is why Python can drive neural networks on GPUs.</p>""",
 example="<p>A 10-line Python script reads a CSV export, calls an API for each row and writes a JSON report – a task that would take hours by hand runs in seconds every night.</p>",
 mis=["<strong>“Python is too slow for AI.”</strong> The heavy maths runs in optimised C/CUDA libraries Python calls.",
      "<strong>“Python is only for beginners.”</strong> It runs at huge scale in industry and research.",
      "<strong>“Indentation is just style.”</strong> In Python it defines the program structure."],
 quiz=[Q("What defines a code block in Python?",["Curly braces","Indentation","Semicolons","Comments"],1,"Python uses indentation for blocks."),
       Q("How are third-party packages usually installed?",["apt only","pip","ssh","curl into /etc"],1,"pip installs packages from PyPI.")]),
 de=dict(title="Python",term="Python",aliases=["Python","pip"],
 short="Eine gut lesbare Allzweck-Programmiersprache – die Hauptsprache für KI und Automatisierung.",
 simple="<p>Python liest sich fast wie normales Englisch. Deshalb lernen Anfänger es schnell. Trotzdem ist es keine Spielzeugsprache: Mit Python werden KI-Modelle trainiert, Webserver betrieben, Daten ausgewertet und unzählige Aufgaben automatisiert.</p><p>Fast alle KI-Bibliotheken erscheinen zuerst für Python.</p>",
 internals="""<p>Python wird <strong>interpretiert</strong>. Du schreibst eine <code>.py</code>-Datei und startest sie direkt. Ein Programm namens Interpreter übersetzt sie dabei Schritt für Schritt. Einen eigenen Übersetzungsschritt vorher gibt es nicht.</p>
<p>Python ist <strong>dynamisch typisiert</strong>. Du musst nicht angeben, ob eine Variable eine Zahl oder ein Text ist. Das wird erst beim Ausführen geprüft. Wer möchte, kann trotzdem Typen angeben (Type Hints). Dann finden Werkzeuge Fehler früher.</p>
<p>Die Einrückung legt fest, welche Zeilen zusammengehören. Die wichtigsten Datentypen sind <code>list</code> (Liste), <code>dict</code> (Wörterbuch aus Schlüssel und Wert), <code>str</code> (Text) und <code>int</code> (ganze Zahl). Zusatzpakete installierst du mit <code>pip</code>, am besten in einer eigenen virtuellen Umgebung pro Projekt.</p>
<p>Reines Python ist eher langsam. Die rechenintensive Arbeit erledigen aber Bibliotheken, die in C, C++ oder CUDA geschrieben sind, zum Beispiel NumPy oder PyTorch. Deshalb kann Python trotzdem neuronale Netze auf Grafikkarten steuern.</p>""",
 example="<p>Ein Python-Skript mit zehn Zeilen liest eine CSV-Datei ein, ruft für jede Zeile eine API auf und speichert das Ergebnis als JSON-Bericht. Was früher Stunden Handarbeit war, läuft jetzt jede Nacht automatisch in wenigen Sekunden.</p>",
 mis=["<strong>„Python ist zu langsam für KI.“</strong> Die schweren Berechnungen laufen in schnellen C- und CUDA-Bibliotheken. Python gibt nur die Befehle.",
      "<strong>„Python ist nur was für Anfänger.“</strong> Große Firmen und Forschungslabore setzen Python in riesigem Umfang ein.",
      "<strong>„Die Einrückung ist nur eine Stilfrage.“</strong> In Python bestimmt sie, wie das Programm aufgebaut ist. Falsch eingerückter Code funktioniert nicht."],
 quiz=[Q("Was legt in Python einen Codeblock fest?",["Geschweifte Klammern","Einrückung","Semikolons","Kommentare"],1,"Python nutzt Einrückung für Blöcke."),
       Q("Wie installiert man meist Fremdpakete?",["Nur mit apt","Mit pip","Mit ssh","Per curl nach /etc"],1,"pip installiert Pakete aus PyPI.")]))

art("json","programming",("flow",["text: {\"name\": \"Ada\"}","parse","object in memory","serialize","text again"]),
 code=("json","""{
  "id": 7,
  "name": "Ada Lovelace",
  "active": true,
  "roles": ["admin", "editor"],
  "address": { "city": "London", "zip": null },
  "score": 98.5
}"""),
 related=["rest-apis","apis","python","function-calling"],
 en=dict(title="JSON",term="JSON",aliases=["JSON","JSON Schema","JavaScript Object Notation"],
 short="A simple text format for structured data – the common language of web APIs.",
 simple="<p>JSON writes data as nested lists and labelled values in plain text. It is easy for humans to read and for every programming language to parse – so almost every API, configuration file and LLM tool call uses it.</p>",
 internals="""<p>Six building blocks: <strong>objects</strong> <code>{"key": value}</code>, <strong>arrays</strong> <code>[1, 2]</code>, <strong>strings</strong> in double quotes, <strong>numbers</strong>, <code>true/false</code> and <code>null</code>. They nest freely.</p>
<p>Strict rules: keys must be double-quoted strings, no trailing commas, no comments. Converting text → data is <em>parsing</em>; data → text is <em>serialising</em>. Over HTTP it is labelled <code>Content-Type: application/json</code>.</p>
<p><strong>JSON Schema</strong> describes what valid JSON must look like (required keys, types) – used for API validation and for describing tools in function calling.</p>""",
 example="<p>A weather API returns <code>{\"city\": \"Berlin\", \"temp_c\": 4.5}</code>. Your Python code does <code>json.loads(text)[\"temp_c\"]</code> and gets <code>4.5</code> as a number.</p>",
 mis=["<strong>“JSON is JavaScript.”</strong> It came from JavaScript syntax but is language-independent.",
      "<strong>“Single quotes are fine.”</strong> JSON requires double quotes.",
      "<strong>“JSON supports comments.”</strong> Standard JSON does not."],
 quiz=[Q("Which is valid JSON?",["{name: 'Ada'}","{\"name\": \"Ada\"}","{\"name\": \"Ada\",}","<name>Ada</name>"],1,"Keys and strings need double quotes; no trailing comma."),
       Q("Turning JSON text into a data structure is called…",["Hashing","Parsing","Routing","Tokenizing"],1,"Parsing turns text into data.")]),
 de=dict(title="JSON",term="JSON",aliases=["JSON","JSON Schema","JavaScript Object Notation"],
 short="Ein einfaches Textformat für strukturierte Daten – die gemeinsame Sprache von Web-APIs.",
 simple="<p>JSON ist ein Textformat, mit dem man Daten ordentlich aufschreibt. Es besteht aus Listen und benannten Werten, die man ineinander verschachteln kann.</p><p>Menschen können JSON gut lesen, und jede Programmiersprache kann es verarbeiten. Deshalb nutzen es fast alle APIs, viele Konfigurationsdateien und auch Sprachmodelle beim Aufrufen von Tools.</p>",
 internals="""<p>JSON kennt nur sechs Bausteine:</p>
<ul><li><strong>Objekte</strong> mit benannten Werten: <code>{"key": value}</code></li>
<li><strong>Arrays</strong>, also Listen: <code>[1, 2]</code></li>
<li><strong>Strings</strong>, also Text in doppelten Anführungszeichen</li>
<li><strong>Zahlen</strong></li>
<li><code>true</code> und <code>false</code></li>
<li><code>null</code> für „kein Wert“</li></ul>
<p>Diese Bausteine lassen sich beliebig ineinander schachteln.</p>
<p>Die Regeln sind streng. Namen müssen in doppelten Anführungszeichen stehen. Nach dem letzten Eintrag darf kein Komma folgen. Kommentare sind nicht erlaubt. Wenn ein Programm JSON-Text in Daten umwandelt, nennt man das <em>Parsen</em>. Den umgekehrten Weg nennt man <em>Serialisieren</em>. Bei HTTP erkennt man JSON am Header <code>Content-Type: application/json</code>.</p>
<p>Mit <strong>JSON Schema</strong> beschreibt man, wie gültiges JSON aussehen muss, also welche Felder Pflicht sind und welchen Typ sie haben. Das nutzt man, um API-Eingaben zu prüfen und um Tools beim Function Calling zu beschreiben.</p>""",
 example="<p>Eine Wetter-API antwortet mit <code>{\"city\": \"Berlin\", \"temp_c\": 4.5}</code>. In Python schreibst du <code>json.loads(text)[\"temp_c\"]</code> und bekommst die Zahl <code>4.5</code>, mit der du direkt weiterrechnen kannst.</p>",
 mis=["<strong>„JSON ist JavaScript.“</strong> Die Schreibweise stammt aus JavaScript. JSON funktioniert aber mit jeder Programmiersprache.",
      "<strong>„Einfache Anführungszeichen gehen auch.“</strong> Nein. JSON verlangt doppelte Anführungszeichen.",
      "<strong>„In JSON kann man Kommentare schreiben.“</strong> Im normalen JSON geht das nicht."],
 quiz=[Q("Was ist gültiges JSON?",["{name: 'Ada'}","{\"name\": \"Ada\"}","{\"name\": \"Ada\",}","<name>Ada</name>"],1,"Schlüssel und Strings brauchen doppelte Anführungszeichen; kein Komma am Ende."),
       Q("JSON-Text in eine Datenstruktur umwandeln heißt …",["Hashen","Parsen","Routen","Tokenisieren"],1,"Parsen verwandelt Text in Daten.")]))

art("sql","programming",("flow",["SELECT … WHERE …","database engine (query planner + index)","table rows","result set"]),
 code=("sql","""CREATE TABLE users (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL,
  city  TEXT
);
CREATE TABLE orders (
  id      INTEGER PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  total   REAL
);

INSERT INTO users (name, city) VALUES ('Ada', 'London'), ('Linus', 'Helsinki');
INSERT INTO orders (user_id, total) VALUES (1, 30.0), (1, 12.5), (2, 99.0);

-- revenue per user, biggest first
SELECT u.name, SUM(o.total) AS revenue
FROM users u JOIN orders o ON o.user_id = u.id
GROUP BY u.name
ORDER BY revenue DESC;"""),
 related=["python","vector-databases","rest-apis","authentication"],
 en=dict(title="SQL & Databases",term="SQL",aliases=["SQL","database","databases","relational database","SQL injection","PostgreSQL","SQLite","MySQL"],
 short="The standard language for storing and querying data in relational databases.",
 simple="<p>A relational database is a set of very powerful spreadsheets (tables) that can reference each other. SQL is how you ask questions: “show all orders from customers in Berlin, sorted by price” – in one readable sentence.</p>",
 internals="""<p>Data lives in <strong>tables</strong> of rows and columns. Each row has a <strong>primary key</strong>; a <strong>foreign key</strong> links rows across tables (an order belongs to a user). <code>JOIN</code> combines them at query time.</p>
<p>SQL is <em>declarative</em>: you say <em>what</em> you want, the database’s query planner decides <em>how</em>, using <strong>indexes</strong> (like a book index) to avoid scanning every row. <strong>Transactions</strong> guarantee that related changes happen all-or-nothing (ACID).</p>
<p>Security: never paste user input into SQL strings – use parameterised queries, or attackers can run their own SQL (<em>SQL injection</em>).</p>""",
 example="<p>Behind an online shop’s REST API, <code>GET /users/7/orders</code> becomes <code>SELECT * FROM orders WHERE user_id = ?</code> with 7 as a parameter. The JSON response is built from the rows.</p>",
 mis=["<strong>“SQL is a database.”</strong> SQL is the language; PostgreSQL, MySQL and SQLite are databases.",
      "<strong>“Building queries with string concatenation is fine.”</strong> That causes SQL injection – use parameters.",
      "<strong>“NoSQL replaced SQL.”</strong> Both are widely used; relational databases are still the default for most apps."],
 quiz=[Q("What protects against SQL injection?",["Longer table names","Parameterised queries","More indexes","Using UDP"],1,"Parameters keep user input separate from the SQL code."),
       Q("What does a JOIN do?",["Deletes tables","Combines rows of related tables","Encrypts data","Creates a backup"],1,"JOIN combines rows from tables via matching keys.")]),
 de=dict(title="SQL & Datenbanken",term="SQL",aliases=["SQL","Datenbank","Datenbanken","relationale Datenbank","SQL-Injection","PostgreSQL","SQLite","MySQL"],
 short="Die Standardsprache, um Daten in relationalen Datenbanken zu speichern und abzufragen.",
 simple="<p>Eine relationale Datenbank besteht aus Tabellen, ähnlich wie in Excel. Der Unterschied: Die Tabellen können aufeinander verweisen, und sie kommen mit Millionen Zeilen zurecht.</p><p>Mit SQL stellst du der Datenbank Fragen, zum Beispiel: „Zeig mir alle Bestellungen von Kunden aus Berlin, sortiert nach Preis.“ Das schreibst du in einem Befehl, der sich fast wie ein englischer Satz liest.</p>",
 internals="""<p>Daten liegen in <strong>Tabellen</strong> mit Zeilen und Spalten. Jede Zeile hat einen <strong>Primärschlüssel</strong>, eine eindeutige Nummer. Ein <strong>Fremdschlüssel</strong> verweist auf eine Zeile in einer anderen Tabelle. So weiß die Datenbank zum Beispiel, zu welchem Nutzer eine Bestellung gehört. Mit <code>JOIN</code> verbindest du die Tabellen bei einer Abfrage.</p>
<p>SQL ist <em>deklarativ</em>. Du beschreibst, <em>was</em> du haben willst. <em>Wie</em> die Datenbank das findet, entscheidet sie selbst. Dabei helfen ihr <strong>Indizes</strong>. Sie funktionieren wie das Stichwortverzeichnis in einem Buch, damit die Datenbank nicht jede Zeile einzeln durchsuchen muss.</p>
<p><strong>Transaktionen</strong> sorgen dafür, dass zusammengehörige Änderungen entweder ganz oder gar nicht passieren. Bei einer Überweisung wird also nie Geld abgebucht, ohne auf dem anderen Konto anzukommen. Diese Garantien fasst man unter dem Begriff ACID zusammen.</p>
<p>Ganz wichtig für die Sicherheit: Setz Nutzereingaben nie direkt in einen SQL-Befehl ein. Nutz stattdessen Parameter. Sonst können Angreifer eigene SQL-Befehle einschleusen. Diesen Angriff nennt man <em>SQL-Injection</em>.</p>""",
 example="<p>Ein Onlineshop hat eine REST-API. Fragt das Frontend <code>GET /users/7/orders</code> an, macht der Server daraus die Abfrage <code>SELECT * FROM orders WHERE user_id = ?</code> und setzt die 7 als Parameter ein. Aus den gefundenen Zeilen baut er die JSON-Antwort.</p>",
 mis=["<strong>„SQL ist eine Datenbank.“</strong> SQL ist die Sprache. PostgreSQL, MySQL und SQLite sind Datenbanken, die diese Sprache verstehen.",
      "<strong>„Ich kann Abfragen einfach aus Text zusammenkleben.“</strong> Genau so entsteht SQL-Injection. Nutze immer Parameter.",
      "<strong>„NoSQL hat SQL abgelöst.“</strong> Beides wird viel genutzt. Für die meisten Apps sind relationale Datenbanken weiterhin die erste Wahl."],
 quiz=[Q("Was schützt vor SQL-Injection?",["Längere Tabellennamen","Parametrisierte Abfragen","Mehr Indizes","UDP nutzen"],1,"Parameter trennen Nutzereingaben vom SQL-Code."),
       Q("Was macht ein JOIN?",["Löscht Tabellen","Verbindet Zeilen zusammengehöriger Tabellen","Verschlüsselt Daten","Erstellt ein Backup"],1,"JOIN verbindet Zeilen über passende Schlüssel.")]))

art("rest-apis","programming",("flow",["Client","GET /users/7","REST API (resources)","200 OK + JSON"]),
 code=("http","""GET    /users          → 200 list of users
GET    /users/7        → 200 one user       | 404 if missing
POST   /users          → 201 Created        (JSON body = new user)
PATCH  /users/7        → 200 updated fields
DELETE /users/7        → 204 No Content

POST /users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer <token>

{"name": "Ada"}"""),
 related=["apis","http","json","sql","authentication"],
 en=dict(title="REST APIs",term="REST",aliases=["REST","REST API","REST APIs","RESTful","endpoint","endpoints"],
 short="A design style for web APIs built around resources, URLs and HTTP methods.",
 simple="<p>REST organises an API like a filing cabinet: every thing (user, order, post) has its own address, and you use a small set of verbs – read, create, change, delete – on those addresses. Once you know the pattern, most APIs feel familiar.</p>",
 internals="""<p><strong>Resources</strong> are nouns in the URL: <code>/users</code> (collection), <code>/users/7</code> (one item), <code>/users/7/orders</code> (nested). Each URL is an <strong>endpoint</strong>.</p>
<p><strong>HTTP methods</strong> are the verbs: GET read, POST create, PUT replace, PATCH update, DELETE remove. <strong>Status codes</strong> report the result: 200, 201 Created, 204, 400, 401, 404, 500.</p>
<p>REST is stateless – each request carries its own authentication (access token). Bodies are usually JSON. Good APIs add pagination (<code>?page=2</code>), filtering (<code>?city=Berlin</code>) and versioning (<code>/v1/</code>).</p>""",
 example="<p>A to-do app’s frontend calls <code>GET /todos</code> to show the list, <code>POST /todos</code> to add one, <code>PATCH /todos/3</code> with <code>{\"done\": true}</code> to tick it off and <code>DELETE /todos/3</code> to remove it.</p>",
 mis=["<strong>“Any HTTP API is REST.”</strong> REST means resource-oriented URLs and proper method use – <code>/getUserById?id=7</code> isn’t really REST.",
      "<strong>“Use POST for everything.”</strong> Correct methods let caches, browsers and tools behave correctly.",
      "<strong>“REST requires JSON.”</strong> JSON is typical, not mandatory."],
 quiz=[Q("Which request creates a new user?",["GET /users","POST /users","DELETE /users/7","GET /users/new"],1,"POST to the collection creates a resource."),
       Q("Which status code fits a successful creation?",["200","201","404","500"],1,"201 Created.")]),
 de=dict(title="REST-APIs",term="REST",aliases=["REST","REST-API","REST-APIs","RESTful","Endpunkt","Endpunkte"],
 short="Ein Designstil für Web-APIs, aufgebaut aus Ressourcen, URLs und HTTP-Methoden.",
 simple="<p>REST ist eine Art, eine API zu ordnen, ähnlich wie einen Aktenschrank. Jedes Ding, also ein Nutzer, eine Bestellung oder ein Beitrag, hat seine eigene Adresse. Mit diesen Adressen machst du immer nur wenige Dinge: lesen, anlegen, ändern oder löschen.</p><p>Wenn du dieses Muster einmal verstanden hast, kommen dir die meisten APIs sofort bekannt vor.</p>",
 internals="""<p><strong>Ressourcen</strong> sind die Dinge, um die es geht. Sie stehen als Substantive in der URL:</p>
<ul><li><code>/users</code> steht für alle Nutzer.</li>
<li><code>/users/7</code> steht für einen bestimmten Nutzer.</li>
<li><code>/users/7/orders</code> steht für die Bestellungen dieses Nutzers.</li></ul>
<p>Jede dieser URLs ist ein <strong>Endpunkt</strong>.</p>
<p>Die <strong>HTTP-Methoden</strong> sind die Verben: GET liest, POST legt an, PUT ersetzt, PATCH ändert, DELETE löscht. Der <strong>Statuscode</strong> meldet, wie es ausgegangen ist. 200 heißt OK, 201 heißt „angelegt“, 404 heißt „nicht gefunden“, 500 heißt „Fehler auf dem Server“.</p>
<p>REST ist zustandslos. Jede Anfrage muss also ihr eigenes Zugriffstoken mitbringen. Die Daten werden meist als JSON verschickt. Gute APIs bieten außerdem Seiten (<code>?page=2</code>), Filter (<code>?city=Berlin</code>) und eine Versionsnummer in der URL (<code>/v1/</code>).</p>""",
 example="<p>Eine To-do-App nutzt eine REST-API. Mit <code>GET /todos</code> holt sie die Liste. Mit <code>POST /todos</code> fügt sie eine neue Aufgabe hinzu. Mit <code>PATCH /todos/3</code> und dem Inhalt <code>{\"done\": true}</code> hakt sie Aufgabe 3 ab. Mit <code>DELETE /todos/3</code> löscht sie die Aufgabe.</p>",
 mis=["<strong>„Jede HTTP-API ist eine REST-API.“</strong> Zu REST gehören Adressen für Dinge und die passenden Methoden. Eine Adresse wie <code>/getUserById?id=7</code> ist eigentlich kein REST.",
      "<strong>„Ich nehme einfach für alles POST.“</strong> Mit den richtigen Methoden funktionieren Caches, Browser und Werkzeuge so, wie sie sollen.",
      "<strong>„REST funktioniert nur mit JSON.“</strong> JSON ist üblich, aber nicht vorgeschrieben."],
 quiz=[Q("Welche Anfrage legt einen neuen Nutzer an?",["GET /users","POST /users","DELETE /users/7","GET /users/new"],1,"POST an die Sammlung legt eine Ressource an."),
       Q("Welcher Statuscode passt zu erfolgreichem Anlegen?",["200","201","404","500"],1,"201 Created.")]))
