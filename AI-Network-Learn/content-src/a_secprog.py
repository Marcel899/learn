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
 simple="<p>Verschlüsselung ist ein Tresor für Daten. Jeder kann den Tresor sehen, aber nur wer den Schlüssel hat, kann ihn öffnen. Deine Nachrichten, Passwörter auf dem Weg zur Website und Dateien auf dem Handy sind so geschützt.</p>",
 internals="""<p><strong>Symmetrische Verschlüsselung</strong> (z. B. AES): Derselbe Schlüssel schließt auf und zu. Sehr schnell – für den Großteil der Daten. Problem: Wie tauschen zwei Parteien den Schlüssel sicher aus?</p>
<p><strong>Asymmetrische / Public-Key-Kryptografie</strong> (z. B. RSA, elliptische Kurven): ein Schlüsselpaar. Den öffentlichen Schlüssel darf jeder haben; nur der passende private Schlüssel kann entschlüsseln oder signieren. Langsamer, daher wird damit ein symmetrischer Schlüssel vereinbart – genau das tun TLS bei HTTPS und SSH.</p>
<p><strong>Hashing</strong> (z. B. SHA-256) ist verwandt, aber anders: ein Einweg-Fingerabdruck, der nicht umkehrbar ist – für Integritätsprüfungen und zum Speichern von Passwörtern.</p>
<p>Sicherheit beruht darauf, die Schlüssel geheim zu halten – nicht den Algorithmus.</p>""",
 example="<p>Messenger nutzen Ende-zu-Ende-Verschlüsselung: Dein Handy verschlüsselt jede Nachricht mit einem Schlüssel, den nur das Handy deiner Freundin hat. Selbst die Firma, die die Server betreibt, sieht nur Chiffretext.</p>",
 mis=["<strong>„Hashing ist Verschlüsselung.“</strong> Verschlüsselung lässt sich mit dem Schlüssel umkehren; ein Hash gar nicht.",
      "<strong>„Ein selbst erfundener Algorithmus ist sicherer.“</strong> Bewährte Standards nutzen – Eigenbau-Krypto bricht fast immer.",
      "<strong>„Verschlüsselt heißt anonym.“</strong> Metadaten (wer, wann, wie viel) sind oft trotzdem sichtbar."],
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
 simple="<p>Im Hotel ist das Vorzeigen des Ausweises an der Rezeption <strong>Authentifizierung</strong> („du bist Ada“). Die Schlüsselkarte, die nur Zimmer 214 öffnet, ist <strong>Autorisierung</strong> („Ada darf in 214“). Websites und APIs machen dasselbe mit Passwörtern, Tokens und Berechtigungen.</p>",
 internals="""<p><strong>Faktoren:</strong> etwas, das du weißt (Passwort), hast (Handy, Sicherheitsschlüssel) oder bist (Fingerabdruck). Zwei kombiniert = 2FA/MFA.</p>
<p><strong>Passwörter</strong> werden nie im Klartext gespeichert – nur als langsamer, gesalzener Hash (bcrypt, Argon2). Beim Login wird der Versuch gehasht und verglichen.</p>
<p><strong>Angemeldet bleiben:</strong> Weil HTTP zustandslos ist, gibt der Server ein Sitzungs-Cookie oder ein Zugriffstoken (oft ein JWT) aus, das der Client bei jeder Anfrage im <code>Authorization</code>-Header mitschickt.</p>
<p><strong>Delegation:</strong> OAuth erlaubt, einer App begrenzten Zugriff zu geben („Kalender lesen“), ohne ihr das Passwort zu verraten – genutzt von „Anmelden mit …“-Buttons und MCP-Servern.</p>
<p>Alles muss über HTTPS laufen, sonst können Tokens gestohlen werden.</p>""",
 example="<p>Du loggst dich mit Passwort + Code aus deiner Authenticator-App ein. Der Server gibt ein Zugriffstoken zurück, das 1 Stunde gilt. Der Browser hängt es an jeden API-Aufruf; der Server prüft es und deine Rolle („Betrachter“ darf lesen, „Admin“ darf löschen).</p>",
 mis=["<strong>„Authentifizierung und Autorisierung sind dasselbe.“</strong> Wer du bist ≠ was du darfst.",
      "<strong>„Passwörter mit SHA-256 hashen reicht.“</strong> Langsame, gesalzene Passwort-Hashes wie bcrypt oder Argon2 nutzen.",
      "<strong>„SMS-Codes sind absolut sicher.“</strong> Besser als nichts, aber Authenticator-Apps oder Hardware-Schlüssel sind stärker."],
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
 simple="<p>Eine Firewall ist ein Türsteher vor einem Netzwerk oder Server. Sie prüft jede ein- (und aus-)gehende Verbindung gegen eine Liste: „HTTPS auf Port 443? Rein. Datenbank-Port aus dem Internet? Nicht auf der Liste – blockiert.“</p>",
 internals="""<p>Regeln prüfen Quell-/Ziel-IP-Adresse, Port und Protokoll (TCP oder UDP) und entscheiden <em>erlauben</em> oder <em>verweigern</em>. Regeln werden der Reihe nach geprüft; eine gute Grundeinstellung ist „alles Eingehende verweigern, dann nur Nötiges erlauben“.</p>
<p><strong>Zustandsbehaftete</strong> Firewalls merken sich Verbindungen, die du gestartet hast – Antworten dürfen automatisch zurück. Heimrouter machen das zusammen mit NAT, das deine Geräte auch hinter einer öffentlichen IP versteckt.</p>
<p>Arten: Host-Firewalls auf dem Server (<code>ufw</code>, <code>nftables</code>), Netzwerk-Firewalls und Cloud-Security-Groups sowie Web Application Firewalls (WAF), die HTTP-Inhalte prüfen.</p>""",
 example="<p>Ein VPS betreibt eine Website und eine Datenbank. Die Firewall erlaubt 443 von überall, 22 nur von der IP der Admin und sperrt den Datenbank-Port komplett – selbst wenn das Datenbank-Passwort leakt, erreicht sie niemand aus dem Internet.</p>",
 mis=["<strong>„Eine Firewall macht mich komplett sicher.“</strong> Sie blockt unerwünschte Verbindungen, aber keine Fehler in Apps, die du freigibst.",
      "<strong>„Ping blockieren versteckt meinen Server.“</strong> Portscans finden offene Dienste trotzdem.",
      "<strong>„Docker-Ports schützt ufw.“</strong> Docker kann ufw-Regeln umgehen – Ports an localhost binden oder sorgfältig konfigurieren."],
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
 simple="<p>Python liest sich fast wie Englisch, daher lernen Anfänger es schnell – trotzdem treibt es KI-Forschung, Webserver, Datenanalyse und unzählige Automatisierungsskripte an. Die meisten KI-Bibliotheken und LLM-SDKs gibt es zuerst für Python.</p>",
 internals="""<p>Python wird <strong>interpretiert</strong>: Der Interpreter übersetzt deine <code>.py</code>-Datei in Bytecode und führt ihn aus – kein separater Build-Schritt. Es ist <strong>dynamisch typisiert</strong> (Typen werden zur Laufzeit geprüft; optionale Type Hints helfen Werkzeugen, Fehler zu finden).</p>
<p>Einrückung legt Codeblöcke fest. Wichtige Datentypen: <code>list</code>, <code>dict</code>, <code>str</code>, <code>int</code>. Pakete installiert man mit <code>pip</code> aus PyPI, am besten in einer virtuellen Umgebung.</p>
<p>Reines Python ist relativ langsam, aber die schwere Arbeit läuft in Bibliotheken in C/C++/CUDA (NumPy, PyTorch) – deshalb kann Python neuronale Netze auf GPUs steuern.</p>""",
 example="<p>Ein 10-Zeilen-Python-Skript liest einen CSV-Export, ruft pro Zeile eine API auf und schreibt einen JSON-Bericht – eine Aufgabe von Stunden läuft jede Nacht in Sekunden.</p>",
 mis=["<strong>„Python ist zu langsam für KI.“</strong> Die schwere Mathematik läuft in optimierten C/CUDA-Bibliotheken, die Python aufruft.",
      "<strong>„Python ist nur für Anfänger.“</strong> Es läuft in Industrie und Forschung in riesigem Maßstab.",
      "<strong>„Einrückung ist nur Stil.“</strong> In Python bestimmt sie die Programmstruktur."],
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
 simple="<p>JSON schreibt Daten als verschachtelte Listen und benannte Werte in reinem Text. Für Menschen leicht lesbar und von jeder Programmiersprache verarbeitbar – daher nutzen es fast alle APIs, Konfigurationsdateien und LLM-Tool-Aufrufe.</p>",
 internals="""<p>Sechs Bausteine: <strong>Objekte</strong> <code>{"key": value}</code>, <strong>Arrays</strong> <code>[1, 2]</code>, <strong>Strings</strong> in doppelten Anführungszeichen, <strong>Zahlen</strong>, <code>true/false</code> und <code>null</code>. Sie lassen sich beliebig verschachteln.</p>
<p>Strenge Regeln: Schlüssel müssen Strings in doppelten Anführungszeichen sein, kein Komma am Ende, keine Kommentare. Text → Daten heißt <em>Parsen</em>; Daten → Text <em>Serialisieren</em>. Über HTTP wird es als <code>Content-Type: application/json</code> gekennzeichnet.</p>
<p><strong>JSON Schema</strong> beschreibt, wie gültiges JSON aussehen muss (Pflichtfelder, Typen) – für API-Validierung und zur Beschreibung von Tools beim Function Calling.</p>""",
 example="<p>Eine Wetter-API liefert <code>{\"city\": \"Berlin\", \"temp_c\": 4.5}</code>. Dein Python-Code macht <code>json.loads(text)[\"temp_c\"]</code> und bekommt <code>4.5</code> als Zahl.</p>",
 mis=["<strong>„JSON ist JavaScript.“</strong> Es stammt aus der JavaScript-Syntax, ist aber sprachunabhängig.",
      "<strong>„Einfache Anführungszeichen gehen auch.“</strong> JSON verlangt doppelte.",
      "<strong>„JSON erlaubt Kommentare.“</strong> Standard-JSON nicht."],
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
 simple="<p>Eine relationale Datenbank ist eine Sammlung sehr mächtiger Tabellen, die aufeinander verweisen können. Mit SQL stellst du Fragen: „Zeig alle Bestellungen von Kunden aus Berlin, sortiert nach Preis“ – in einem lesbaren Satz.</p>",
 internals="""<p>Daten liegen in <strong>Tabellen</strong> aus Zeilen und Spalten. Jede Zeile hat einen <strong>Primärschlüssel</strong>; ein <strong>Fremdschlüssel</strong> verknüpft Zeilen über Tabellen hinweg (eine Bestellung gehört zu einem Nutzer). <code>JOIN</code> verbindet sie bei der Abfrage.</p>
<p>SQL ist <em>deklarativ</em>: Du sagst, <em>was</em> du willst; der Query Planner der Datenbank entscheidet, <em>wie</em> – mit <strong>Indizes</strong> (wie ein Buchregister), um nicht jede Zeile zu durchsuchen. <strong>Transaktionen</strong> garantieren, dass zusammengehörige Änderungen ganz oder gar nicht passieren (ACID).</p>
<p>Sicherheit: Nutzereingaben nie in SQL-Strings einfügen – parametrisierte Abfragen nutzen, sonst können Angreifer eigenes SQL ausführen (<em>SQL-Injection</em>).</p>""",
 example="<p>Hinter der REST-API eines Onlineshops wird <code>GET /users/7/orders</code> zu <code>SELECT * FROM orders WHERE user_id = ?</code> mit 7 als Parameter. Aus den Zeilen entsteht die JSON-Antwort.</p>",
 mis=["<strong>„SQL ist eine Datenbank.“</strong> SQL ist die Sprache; PostgreSQL, MySQL und SQLite sind Datenbanken.",
      "<strong>„Abfragen per Stringverkettung bauen ist okay.“</strong> Das führt zu SQL-Injection – Parameter nutzen.",
      "<strong>„NoSQL hat SQL ersetzt.“</strong> Beides ist verbreitet; relationale Datenbanken sind für die meisten Apps weiterhin Standard."],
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
 simple="<p>REST ordnet eine API wie einen Aktenschrank: Jedes Ding (Nutzer, Bestellung, Beitrag) hat eine eigene Adresse, und du nutzt wenige Verben – lesen, anlegen, ändern, löschen – auf diesen Adressen. Kennst du das Muster, wirken die meisten APIs vertraut.</p>",
 internals="""<p><strong>Ressourcen</strong> sind Substantive in der URL: <code>/users</code> (Sammlung), <code>/users/7</code> (ein Element), <code>/users/7/orders</code> (verschachtelt). Jede URL ist ein <strong>Endpunkt</strong>.</p>
<p><strong>HTTP-Methoden</strong> sind die Verben: GET lesen, POST anlegen, PUT ersetzen, PATCH ändern, DELETE löschen. <strong>Statuscodes</strong> melden das Ergebnis: 200, 201 Created, 204, 400, 401, 404, 500.</p>
<p>REST ist zustandslos – jede Anfrage bringt ihre eigene Authentifizierung (Zugriffstoken) mit. Bodies sind meist JSON. Gute APIs bieten Seitenumbruch (<code>?page=2</code>), Filter (<code>?city=Berlin</code>) und Versionierung (<code>/v1/</code>).</p>""",
 example="<p>Das Frontend einer To-do-App ruft <code>GET /todos</code> für die Liste auf, <code>POST /todos</code> zum Hinzufügen, <code>PATCH /todos/3</code> mit <code>{\"done\": true}</code> zum Abhaken und <code>DELETE /todos/3</code> zum Löschen.</p>",
 mis=["<strong>„Jede HTTP-API ist REST.“</strong> REST heißt ressourcenorientierte URLs und korrekte Methoden – <code>/getUserById?id=7</code> ist eigentlich kein REST.",
      "<strong>„Für alles POST nehmen.“</strong> Korrekte Methoden sorgen dafür, dass Caches, Browser und Werkzeuge richtig funktionieren.",
      "<strong>„REST verlangt JSON.“</strong> JSON ist üblich, aber nicht Pflicht."],
 quiz=[Q("Welche Anfrage legt einen neuen Nutzer an?",["GET /users","POST /users","DELETE /users/7","GET /users/new"],1,"POST an die Sammlung legt eine Ressource an."),
       Q("Welcher Statuscode passt zu erfolgreichem Anlegen?",["200","201","404","500"],1,"201 Created.")]))
