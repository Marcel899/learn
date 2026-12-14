from common import art, Q
art("dns","networking","dns.svg",
 code=("bash","""# Ask DNS yourself (dig is part of most Linux systems)
dig example.com A +short          # → 93.184.216.34
dig www.example.com CNAME +short  # → example.com.
dig example.com MX +short         # → 10 mail.example.com.

# A zone file entry:  name  TTL  class  type  value
# example.com.        300  IN     A     93.184.216.34"""),
 related=["http","hosting","udp","firewalls"],
 en=dict(title="DNS (Domain Name System)",term="DNS",aliases=["DNS","domain name system","DNS lookup","DNS lookups","DNS server"],
 short="The Internet’s phone book: it translates domain names into IP addresses.",
 simple="<p>You remember names like <code>example.com</code>; computers need numbers like <code>93.184.216.34</code>. DNS looks up the number for a name – like your phone’s contact list, but for the whole Internet.</p>",
 internals="""<ol><li>Your device asks a recursive resolver (from your ISP or e.g. 1.1.1.1).</li>
<li>The resolver asks a <strong>root server</strong>, which points to the <code>.com</code> servers.</li>
<li>The <strong>TLD server</strong> points to the domain’s authoritative server.</li>
<li>The <strong>authoritative server</strong> returns the record.</li>
<li>The resolver caches the answer for its TTL and returns it.</li></ol>
<p>Record types: A record (IPv4), AAAA (IPv6), CNAME (alias), MX (mail), NS (name server), TXT (text). Queries normally use UDP on port 53.</p>""",
 example="<p>You move your website to a new hosting provider: you change the A record to the new IP. Visitors switch over as cached answers expire – after at most the TTL (e.g. 300 seconds).</p>",
 mis=["<strong>“DNS stores websites.”</strong> It only stores pointers (records); the site lives on a server.",
      "<strong>“Changes apply instantly everywhere.”</strong> Caches keep old answers until the TTL expires.",
      "<strong>“DNS is encrypted.”</strong> Classic DNS is plain text; DNS over HTTPS (DoH) adds TLS."],
 quiz=[Q("Which record maps a name to an IPv4 address?",["MX","A","CNAME","TXT"],1,"An A record holds an IPv4 address."),
       Q("Which server does the resolver ask first?",["Authoritative","TLD","Root","Web server"],2,"Root → TLD → authoritative.")]),
 de=dict(title="DNS (Domain Name System)",term="DNS",aliases=["DNS","Domain Name System","DNS-Abfrage","DNS-Abfragen","DNS-Server"],
 short="Das Telefonbuch des Internets: übersetzt Domainnamen in IP-Adressen.",
 simple="<p>Du merkst dir Namen wie <code>example.com</code>; Computer brauchen Zahlen wie <code>93.184.216.34</code>. DNS sucht zur Name die Nummer – wie die Kontaktliste im Handy, nur fürs ganze Internet.</p>",
 internals="""<ol><li>Dein Gerät fragt einen rekursiven Resolver (vom Provider oder z. B. 1.1.1.1).</li>
<li>Der Resolver fragt einen <strong>Root-Server</strong>, der auf die <code>.com</code>-Server verweist.</li>
<li>Der <strong>TLD-Server</strong> verweist auf den autoritativen Server der Domain.</li>
<li>Der <strong>autoritative Server</strong> liefert den Eintrag.</li>
<li>Der Resolver speichert die Antwort für ihre TTL und gibt sie zurück.</li></ol>
<p>Eintragstypen: A-Record (IPv4), AAAA (IPv6), CNAME (Alias), MX (Mail), NS (Nameserver), TXT (Text). Abfragen laufen normalerweise über UDP auf Port 53.</p>""",
 example="<p>Du ziehst deine Website zu einem neuen Hosting-Anbieter um: Du änderst den A-Record auf die neue IP. Besucher wechseln, sobald gecachte Antworten ablaufen – spätestens nach der TTL (z. B. 300 Sekunden).</p>",
 mis=["<strong>„DNS speichert Websites.“</strong> Es speichert nur Verweise (Einträge); die Seite liegt auf einem Server.",
      "<strong>„Änderungen gelten sofort überall.“</strong> Caches behalten alte Antworten bis die TTL abläuft.",
      "<strong>„DNS ist verschlüsselt.“</strong> Klassisches DNS ist Klartext; DNS over HTTPS (DoH) ergänzt TLS."],
 quiz=[Q("Welcher Eintrag ordnet einem Namen eine IPv4-Adresse zu?",["MX","A","CNAME","TXT"],1,"Ein A-Record enthält eine IPv4-Adresse."),
       Q("Welchen Server fragt der Resolver zuerst?",["Autoritativ","TLD","Root","Webserver"],2,"Root → TLD → autoritativ.")]))

art("http","networking","http.svg",
 code=("http","""GET /api/users/7 HTTP/1.1
Host: api.example.com
Accept: application/json

HTTP/1.1 200 OK
Content-Type: application/json
Cache-Control: max-age=60

{"id": 7, "name": "Ada"}"""),
 related=["https","rest-apis","tcp","dns","json"],
 en=dict(title="HTTP",term="HTTP",aliases=["HTTP","hypertext transfer protocol","HTTP request","HTTP requests","HTTP response"],
 short="The request/response protocol browsers and servers use to exchange web content.",
 simple="<p>HTTP is the language of the web. Your browser sends a short, structured request (“GET me /index.html”), the server replies with a status code (“200 OK”) and the content. Every page, image and API call travels this way.</p>",
 internals="""<p>A request has a method (GET, POST, PUT, PATCH, DELETE), a path, headers and an optional body. A response has a status code, headers and a body.</p>
<p>HTTP is stateless: each request stands alone, so logins use cookies or access tokens. It runs on top of TCP (HTTP/1.1 and HTTP/2) or QUIC over UDP (HTTP/3). HTTP/1.1 reuses connections; HTTP/2 sends many requests in parallel over one connection.</p>
<p>Status codes: 2xx success, 3xx redirect, 4xx client error (404), 5xx server error.</p>""",
 example="<p>Opening a news site triggers dozens of HTTP requests: one for the HTML, then one per image, stylesheet and script. Browser developer tools (Network tab) show each with method, status code and timing.</p>",
 mis=["<strong>“HTTP is secure.”</strong> Plain HTTP is readable by anyone on the path – use HTTPS.",
      "<strong>“GET can change data safely.”</strong> GET should never change data; caches and crawlers repeat it.",
      "<strong>“404 means the server is down.”</strong> The server works fine – the resource just doesn’t exist."],
 quiz=[Q("Which method should be used to read data?",["POST","GET","DELETE","PATCH"],1,"GET reads data without side effects."),
       Q("What does a 5xx status code mean?",["Client error","Redirect","Server error","Success"],2,"5xx = the server failed.")]),
 de=dict(title="HTTP",term="HTTP",aliases=["HTTP","Hypertext Transfer Protocol","HTTP-Anfrage","HTTP-Anfragen","HTTP-Antwort"],
 short="Das Anfrage/Antwort-Protokoll, mit dem Browser und Server Webinhalte austauschen.",
 simple="<p>HTTP ist die Sprache des Webs. Dein Browser schickt eine kurze, strukturierte Anfrage („GET mir /index.html“), der Server antwortet mit einem Statuscode („200 OK“) und dem Inhalt. Jede Seite, jedes Bild und jeder API-Aufruf reist so.</p>",
 internals="""<p>Eine Anfrage hat eine Methode (GET, POST, PUT, PATCH, DELETE), einen Pfad, Header und optional einen Body. Eine Antwort hat einen Statuscode, Header und einen Body.</p>
<p>HTTP ist zustandslos: Jede Anfrage steht für sich, deshalb nutzen Logins Cookies oder Zugriffstoken. Es läuft auf TCP (HTTP/1.1 und HTTP/2) oder QUIC über UDP (HTTP/3). HTTP/1.1 nutzt Verbindungen mehrfach; HTTP/2 schickt viele Anfragen parallel über eine Verbindung.</p>
<p>Statuscodes: 2xx Erfolg, 3xx Weiterleitung, 4xx Client-Fehler (404), 5xx Server-Fehler.</p>""",
 example="<p>Das Öffnen einer Nachrichtenseite löst Dutzende HTTP-Anfragen aus: eine für das HTML, dann je eine pro Bild, Stylesheet und Skript. Die Entwicklertools des Browsers (Tab „Netzwerk“) zeigen jede mit Methode, Statuscode und Dauer.</p>",
 mis=["<strong>„HTTP ist sicher.“</strong> Reines HTTP kann jeder auf dem Weg mitlesen – HTTPS verwenden.",
      "<strong>„GET darf Daten ändern.“</strong> GET sollte nie Daten ändern; Caches und Crawler wiederholen es.",
      "<strong>„404 heißt, der Server ist aus.“</strong> Der Server läuft – nur die Ressource existiert nicht."],
 quiz=[Q("Welche Methode liest Daten?",["POST","GET","DELETE","PATCH"],1,"GET liest Daten ohne Nebenwirkungen."),
       Q("Was bedeutet ein 5xx-Statuscode?",["Client-Fehler","Weiterleitung","Server-Fehler","Erfolg"],2,"5xx = der Server hat versagt.")]))

art("https","networking",("flow",["Client","TLS handshake: certificate + key exchange","encrypted HTTP","Server :443"]),
 code=("bash","""# Inspect a site's TLS certificate
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null \\
  | openssl x509 -noout -subject -issuer -dates

# Free certificate for your own server (Let's Encrypt)
sudo certbot --nginx -d mysite.example"""),
 related=["http","encryption","authentication","tcp"],
 en=dict(title="HTTPS",term="HTTPS",aliases=["HTTPS"],
 short="HTTP protected by TLS encryption.",
 simple="<p>HTTPS is HTTP inside a locked, tamper-proof envelope. Nobody on the way – the café Wi-Fi, your ISP – can read or change what you send, and a certificate proves you’re talking to the real website. That’s the padlock in your browser.</p>",
 internals="""<ol><li>The browser opens a TCP connection to port 443.</li>
<li><strong>TLS handshake:</strong> the server sends its certificate; the browser checks it was signed by a trusted certificate authority and matches the domain.</li>
<li>Both sides run a key exchange (Diffie-Hellman, using public-key cryptography) to agree on a shared secret without ever sending it.</li>
<li>All HTTP traffic is then encrypted with fast symmetric encryption (e.g. AES) and protected against tampering.</li></ol>
<p>TLS provides confidentiality, integrity and server authentication.</p>""",
 example="<p>On public Wi-Fi you log into your bank. Without HTTPS anyone on the network could read your password. With HTTPS they only see that you connected to the bank’s domain – not what you sent.</p>",
 mis=["<strong>“The padlock means the site is trustworthy.”</strong> It only proves the connection is encrypted to that domain – scammers can have certificates too.",
      "<strong>“HTTPS hides which site I visit.”</strong> The domain name is usually still visible (DNS and the TLS handshake).",
      "<strong>“HTTPS is slow.”</strong> Modern TLS 1.3 adds only one round trip."],
 quiz=[Q("Which default port does HTTPS use?",["80","22","443","53"],2,"HTTPS uses port 443."),
       Q("What does the certificate prove?",["The site is honest","The server owns the domain","The site is fast","The user is logged in"],1,"A valid certificate proves the server is authorised for that domain.")]),
 de=dict(title="HTTPS",term="HTTPS",aliases=["HTTPS"],
 short="HTTP, geschützt durch TLS-Verschlüsselung.",
 simple="<p>HTTPS ist HTTP in einem verschlossenen, fälschungssicheren Umschlag. Niemand unterwegs – das Café-WLAN, dein Provider – kann mitlesen oder etwas ändern, und ein Zertifikat beweist, dass du mit der echten Website sprichst. Das ist das Schloss im Browser.</p>",
 internals="""<ol><li>Der Browser öffnet eine TCP-Verbindung zu Port 443.</li>
<li><strong>TLS-Handshake:</strong> Der Server schickt sein Zertifikat; der Browser prüft, ob eine vertrauenswürdige Zertifizierungsstelle es signiert hat und ob es zur Domain passt.</li>
<li>Beide Seiten führen einen Schlüsselaustausch (Diffie-Hellman, mit Public-Key-Kryptografie) durch und einigen sich auf ein gemeinsames Geheimnis, ohne es je zu senden.</li>
<li>Der gesamte HTTP-Verkehr wird dann mit schneller symmetrischer Verschlüsselung (z. B. AES) verschlüsselt und gegen Manipulation geschützt.</li></ol>
<p>TLS bietet Vertraulichkeit, Integrität und Server-Authentifizierung.</p>""",
 example="<p>Im öffentlichen WLAN loggst du dich bei deiner Bank ein. Ohne HTTPS könnte jeder im Netz dein Passwort lesen. Mit HTTPS sieht man nur, dass du dich mit der Domain der Bank verbunden hast – nicht, was du gesendet hast.</p>",
 mis=["<strong>„Das Schloss heißt, die Seite ist vertrauenswürdig.“</strong> Es beweist nur die verschlüsselte Verbindung zu dieser Domain – auch Betrüger haben Zertifikate.",
      "<strong>„HTTPS verbirgt, welche Seite ich besuche.“</strong> Der Domainname ist meist trotzdem sichtbar (DNS und TLS-Handshake).",
      "<strong>„HTTPS ist langsam.“</strong> Modernes TLS 1.3 kostet nur einen zusätzlichen Hin- und Rückweg."],
 quiz=[Q("Welchen Standardport nutzt HTTPS?",["80","22","443","53"],2,"HTTPS nutzt Port 443."),
       Q("Was beweist das Zertifikat?",["Die Seite ist ehrlich","Der Server ist für die Domain berechtigt","Die Seite ist schnell","Der Nutzer ist eingeloggt"],1,"Ein gültiges Zertifikat beweist, dass der Server für diese Domain berechtigt ist.")]))

art("tcp","networking","tcp-udp.svg",
 code=("python","""# A tiny TCP echo server and client on localhost (no external network)
import socket, threading

def serve():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:   # SOCK_STREAM = TCP
        s.bind(("127.0.0.1", 5050)); s.listen()
        conn, _ = s.accept()            # handshake completed here
        with conn:
            conn.sendall(conn.recv(1024).upper())

threading.Thread(target=serve, daemon=True).start()
import time; time.sleep(0.2)

with socket.create_connection(("127.0.0.1", 5050)) as c:          # SYN → SYN-ACK → ACK
    c.sendall(b"hello tcp")
    print(c.recv(1024))                 # b'HELLO TCP'"""),
 related=["udp","http","firewalls","ssh"],
 en=dict(title="TCP",term="TCP",aliases=["TCP","transmission control protocol","TCP connection","TCP connections"],
 short="A reliable transport protocol: all data arrives, in order, without duplicates.",
 simple="<p>TCP is a registered letter service for data. It first checks the other side is ready, numbers every piece, waits for confirmation and re-sends anything that got lost. Slower than UDP – but nothing goes missing.</p>",
 internals="""<p><strong>Connection setup:</strong> a three-way handshake – <code>SYN</code>, <code>SYN-ACK</code>, <code>ACK</code>.</p>
<p><strong>Reliability:</strong> every byte has a sequence number; the receiver sends acknowledgements (ACKs). Missing data is retransmitted after a timeout, and out-of-order data is re-sorted.</p>
<p><strong>Flow & congestion control:</strong> the sender adjusts its speed to the receiver’s buffer and to network congestion, which is why downloads ramp up.</p>
<p>A connection is identified by source IP address + port and destination IP + port. HTTP/1.1, HTTP/2, SSH and email all use TCP.</p>""",
 example="<p>Downloading a 1 GB file: some packets get lost on the way, but TCP quietly re-sends them, so the file on your disk is byte-for-byte identical to the original.</p>",
 mis=["<strong>“TCP is always better than UDP.”</strong> For live video or games, waiting for re-sent data causes lag.",
      "<strong>“TCP sends messages.”</strong> It sends a byte stream; applications must mark where messages start and end.",
      "<strong>“The handshake encrypts the connection.”</strong> No – encryption comes from TLS on top."],
 quiz=[Q("What is the correct TCP handshake order?",["ACK, SYN, SYN-ACK","SYN, SYN-ACK, ACK","SYN, ACK, FIN","HELLO, OK, GO"],1,"SYN → SYN-ACK → ACK."),
       Q("What does TCP do with lost data?",["Ignores it","Re-sends it","Encrypts it","Sends it to DNS"],1,"Unacknowledged data is retransmitted.")]),
 de=dict(title="TCP",term="TCP",aliases=["TCP","Transmission Control Protocol","TCP-Verbindung","TCP-Verbindungen"],
 short="Ein zuverlässiges Transportprotokoll: alle Daten kommen an, in Reihenfolge, ohne Duplikate.",
 simple="<p>TCP ist ein Einschreiben-Dienst für Daten. Es prüft zuerst, ob die Gegenseite bereit ist, nummeriert jedes Stück, wartet auf Bestätigung und sendet Verlorenes erneut. Langsamer als UDP – aber nichts geht verloren.</p>",
 internals="""<p><strong>Verbindungsaufbau:</strong> ein Drei-Wege-Handshake – <code>SYN</code>, <code>SYN-ACK</code>, <code>ACK</code>.</p>
<p><strong>Zuverlässigkeit:</strong> Jedes Byte hat eine Sequenznummer; der Empfänger schickt Bestätigungen (ACKs). Fehlende Daten werden nach einem Timeout neu gesendet, vertauschte neu sortiert.</p>
<p><strong>Fluss- und Staukontrolle:</strong> Der Sender passt sein Tempo an den Puffer des Empfängers und die Netzlast an – darum werden Downloads allmählich schneller.</p>
<p>Eine Verbindung wird durch Quell-IP-Adresse + Port und Ziel-IP + Port bestimmt. HTTP/1.1, HTTP/2, SSH und E-Mail nutzen TCP.</p>""",
 example="<p>Download einer 1-GB-Datei: Unterwegs gehen Pakete verloren, aber TCP sendet sie still neu – die Datei auf deiner Festplatte ist Byte für Byte identisch mit dem Original.</p>",
 mis=["<strong>„TCP ist immer besser als UDP.“</strong> Bei Live-Video oder Spielen verursacht das Warten auf neu gesendete Daten Ruckler.",
      "<strong>„TCP sendet Nachrichten.“</strong> Es sendet einen Bytestrom; Anwendungen müssen Nachrichtengrenzen selbst markieren.",
      "<strong>„Der Handshake verschlüsselt die Verbindung.“</strong> Nein – Verschlüsselung kommt von TLS obendrauf."],
 quiz=[Q("Welche Reihenfolge hat der TCP-Handshake?",["ACK, SYN, SYN-ACK","SYN, SYN-ACK, ACK","SYN, ACK, FIN","HALLO, OK, LOS"],1,"SYN → SYN-ACK → ACK."),
       Q("Was macht TCP mit verlorenen Daten?",["Ignoriert sie","Sendet sie erneut","Verschlüsselt sie","Schickt sie an DNS"],1,"Unbestätigte Daten werden erneut gesendet.")]))

art("udp","networking",("flow",["Sender","datagram 1","datagram 2 (lost ✗)","datagram 3","Receiver"]),
 code=("python","""# UDP on localhost: no connection, no handshake, no delivery guarantee
import socket

rx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)    # SOCK_DGRAM = UDP
rx.bind(("127.0.0.1", 5353))

tx = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
tx.sendto(b"frame 1", ("127.0.0.1", 5353))              # fire and forget

data, sender = rx.recvfrom(1024)
print(data, sender)"""),
 related=["tcp","dns","firewalls","http"],
 en=dict(title="UDP",term="UDP",aliases=["UDP","user datagram protocol","datagram","datagrams"],
 short="A lightweight transport protocol that sends packets without guarantees.",
 simple="<p>UDP is like throwing postcards into a mailbox: fast and simple, no waiting – but a card may arrive late, out of order or not at all. Perfect when speed matters more than perfection.</p>",
 internals="""<p>A UDP datagram has just an 8-byte header: source port, destination port, length and checksum. No handshake, no acknowledgements, no retransmission, no ordering, no congestion control.</p>
<p>Applications that need some reliability build exactly what they need on top. The best-known example is QUIC, which powers HTTP/3: it adds encryption, ordering per stream and fast recovery on top of UDP.</p>
<p>Typical users: DNS (one small question, one small answer), video calls, online games, live streaming, VPN tunnels.</p>""",
 example="<p>In a video call a lost packet means a tiny glitch for 20 ms. With TCP the whole stream would freeze until the lost packet was re-sent – much worse for a live conversation.</p>",
 mis=["<strong>“UDP is unreliable, so it’s bad.”</strong> It is a deliberate trade-off; many real-time apps prefer it.",
      "<strong>“UDP is always faster.”</strong> It has less overhead, but the network itself is the same speed.",
      "<strong>“Modern web traffic is all TCP.”</strong> HTTP/3 runs over QUIC on UDP."],
 quiz=[Q("Which is typical for UDP?",["Three-way handshake","No delivery guarantee","Guaranteed ordering","Mandatory encryption"],1,"UDP sends without guarantees."),
       Q("Which modern protocol builds on UDP?",["QUIC / HTTP/3","SSH","SMTP","FTP"],0,"QUIC (used by HTTP/3) runs on top of UDP.")]),
 de=dict(title="UDP",term="UDP",aliases=["UDP","User Datagram Protocol","Datagramm","Datagramme"],
 short="Ein leichtgewichtiges Transportprotokoll, das Pakete ohne Garantien sendet.",
 simple="<p>UDP ist wie Postkarten in den Briefkasten werfen: schnell und einfach, kein Warten – aber eine Karte kann zu spät, in falscher Reihenfolge oder gar nicht ankommen. Perfekt, wenn Tempo wichtiger ist als Perfektion.</p>",
 internals="""<p>Ein UDP-Datagramm hat nur einen 8-Byte-Header: Quellport, Zielport, Länge und Prüfsumme. Kein Handshake, keine Bestätigungen, kein erneutes Senden, keine Reihenfolge, keine Staukontrolle.</p>
<p>Anwendungen, die etwas Zuverlässigkeit brauchen, bauen genau das obendrauf. Bekanntestes Beispiel ist QUIC, die Basis von HTTP/3: Es ergänzt Verschlüsselung, Reihenfolge pro Stream und schnelle Fehlerbehebung auf UDP.</p>
<p>Typische Nutzer: DNS (eine kleine Frage, eine kleine Antwort), Videoanrufe, Onlinespiele, Livestreams, VPN-Tunnel.</p>""",
 example="<p>Im Videoanruf bedeutet ein verlorenes Paket einen winzigen Aussetzer von 20 ms. Mit TCP würde der ganze Stream einfrieren, bis das Paket neu gesendet ist – viel schlimmer im Live-Gespräch.</p>",
 mis=["<strong>„UDP ist unzuverlässig, also schlecht.“</strong> Es ist eine bewusste Abwägung; viele Echtzeit-Apps bevorzugen es.",
      "<strong>„UDP ist immer schneller.“</strong> Es hat weniger Overhead, aber das Netz selbst ist gleich schnell.",
      "<strong>„Moderner Webverkehr ist nur TCP.“</strong> HTTP/3 läuft über QUIC auf UDP."],
 quiz=[Q("Was ist typisch für UDP?",["Drei-Wege-Handshake","Keine Zustellgarantie","Garantierte Reihenfolge","Pflicht-Verschlüsselung"],1,"UDP sendet ohne Garantien."),
       Q("Welches moderne Protokoll baut auf UDP auf?",["QUIC / HTTP/3","SSH","SMTP","FTP"],0,"QUIC (genutzt von HTTP/3) läuft auf UDP.")]))
