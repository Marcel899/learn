from common import art, Q
art("vps","infrastructure",("stack",["Your VPS: own OS + apps","Other customers' VPS","Hypervisor (virtualisation)","Physical server hardware"]),
 code=("bash","""# First steps on a fresh VPS (Ubuntu)
ssh root@203.0.113.10                     # log in with your SSH key
adduser deploy && usermod -aG sudo deploy # never work as root
apt update && apt upgrade -y
ufw allow OpenSSH && ufw allow 443/tcp && ufw enable   # firewall
apt install -y docker.io                   # run apps in containers"""),
 related=["hosting","linux","ssh","docker","firewalls"],
 en=dict(title="VPS (Virtual Private Server)",term="VPS",aliases=["VPS","virtual private server","virtual private servers"],
 short="A rented virtual machine on a shared physical server, with full control over its operating system.",
 simple="<p>A VPS is like renting an apartment in a big building: the building (physical server) is shared, but your apartment is private, has its own key and you can furnish it however you like. You get root access to your own Linux system for a few euros a month.</p>",
 internals="""<p>A <strong>hypervisor</strong> (e.g. KVM) splits one physical machine into several virtual machines. Each VM gets a fixed share of CPU, RAM and disk and runs its own kernel and operating system, isolated from its neighbours.</p>
<p>You get a public IP address and connect with SSH. From there you are the administrator: install software, configure the firewall, apply updates and make backups. Compared with containers, VMs are heavier but more strongly isolated.</p>""",
 example="<p>A student rents a 2-CPU / 4 GB VPS, points their domain at it with an A record in DNS, runs their web app in Docker behind HTTPS – a complete production setup for the price of a coffee per month.</p>",
 mis=["<strong>“A VPS is managed for me.”</strong> Usually not – updates, security and backups are your job.",
      "<strong>“A VPS is a dedicated physical server.”</strong> It shares hardware with other customers.",
      "<strong>“Root login with a password is fine.”</strong> Use SSH keys and a non-root user."],
 quiz=[Q("What separates VPSs on one physical machine?",["DNS","A hypervisor","A CDN","JSON"],1,"The hypervisor creates and isolates the virtual machines."),
       Q("Who usually installs security updates on an unmanaged VPS?",["The provider","You","Nobody, it’s automatic","The DNS resolver"],1,"On an unmanaged VPS you are the administrator.")]),
 de=dict(title="VPS (Virtual Private Server)",term="VPS",aliases=["VPS","Virtual Private Server","virtueller privater Server","virtuellen Server"],
 short="Eine gemietete virtuelle Maschine auf einem geteilten physischen Server, mit voller Kontrolle über das Betriebssystem.",
 simple="<p>Ein VPS ist wie eine Mietwohnung in einem großen Haus: Das Haus (der physische Server) wird geteilt, aber deine Wohnung ist privat, hat einen eigenen Schlüssel, und du richtest sie ein, wie du willst. Du bekommst Root-Zugriff auf dein eigenes Linux-System für ein paar Euro im Monat.</p>",
 internals="""<p>Ein <strong>Hypervisor</strong> (z. B. KVM) teilt eine physische Maschine in mehrere virtuelle Maschinen. Jede VM bekommt einen festen Anteil an CPU, RAM und Festplatte und hat einen eigenen Kernel und ein eigenes Betriebssystem, isoliert von den Nachbarn.</p>
<p>Du bekommst eine öffentliche IP-Adresse und verbindest dich per SSH. Ab dann bist du Administrator: Software installieren, Firewall einrichten, Updates und Backups. Im Vergleich zu Containern sind VMs schwerer, aber stärker isoliert.</p>""",
 example="<p>Ein Student mietet einen VPS mit 2 CPUs / 4 GB, zeigt seine Domain per A-Record im DNS darauf und betreibt seine Web-App in Docker hinter HTTPS – ein komplettes Produktiv-Setup für den Preis eines Kaffees im Monat.</p>",
 mis=["<strong>„Ein VPS wird für mich verwaltet.“</strong> Meist nicht – Updates, Sicherheit und Backups sind deine Aufgabe.",
      "<strong>„Ein VPS ist ein eigener physischer Server.“</strong> Er teilt sich die Hardware mit anderen Kunden.",
      "<strong>„Root-Login mit Passwort ist okay.“</strong> SSH-Schlüssel und einen Nicht-Root-Benutzer verwenden."],
 quiz=[Q("Was trennt VPS auf einer physischen Maschine?",["DNS","Ein Hypervisor","Ein CDN","JSON"],1,"Der Hypervisor erzeugt und isoliert die virtuellen Maschinen."),
       Q("Wer spielt bei einem unverwalteten VPS meist Sicherheitsupdates ein?",["Der Anbieter","Du","Niemand, das geht automatisch","Der DNS-Resolver"],1,"Bei einem unverwalteten VPS bist du der Administrator.")]))

art("hosting","infrastructure",("flow",["Domain (registrar)","DNS record","Hosting server","CDN edge cache","Visitor"]),
 code=("nginx","""# /etc/nginx/sites-available/mysite – serve a static site over HTTPS
server {
    listen 443 ssl;
    server_name mysite.example;

    ssl_certificate     /etc/letsencrypt/live/mysite.example/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/mysite.example/privkey.pem;

    root /var/www/mysite;          # your HTML, CSS, JS
    index index.html;
}

server {                           # redirect plain HTTP to HTTPS
    listen 80;
    server_name mysite.example;
    return 301 https://$host$request_uri;
}"""),
 related=["vps","dns","https","docker","linux"],
 en=dict(title="Hosting & Domains",term="Hosting",aliases=["hosting","web hosting","hosting provider","hosting providers","domain name","domain names","CDN","CDNs","content delivery network"],
 short="Running your website or app on a server that is reachable from the Internet.",
 simple="<p>To put a website online you need three things: a <strong>domain</strong> (the name, rented from a registrar), <strong>DNS</strong> (the signpost from the name to a server) and <strong>hosting</strong> (a computer that stores your files and answers requests 24/7). A CDN can add copies close to your visitors.</p>",
 internals="""<p><strong>Hosting types:</strong> static hosting (just files, e.g. GitHub Pages), shared hosting (many sites on one server), a VPS (your own virtual server), managed platforms that run your code for you, and serverless functions.</p>
<p><strong>The request path:</strong> visitor → DNS lookup → (CDN edge) → web server such as nginx → your app. The web server terminates HTTPS with a TLS certificate.</p>
<p><strong>CDN:</strong> a content delivery network keeps cached copies on servers worldwide, cutting latency and protecting the origin from traffic spikes.</p>""",
 example="<p>This learning app is hosted on GitHub Pages: static files, served over HTTPS from GitHub’s CDN, under the address <code>marcel899.github.io</code>. Adding a custom domain only needs a DNS record.</p>",
 mis=["<strong>“Buying a domain gives me a website.”</strong> A domain is only a name; you still need hosting.",
      "<strong>“Static sites can’t be interactive.”</strong> They can run lots of JavaScript – they just have no server-side code.",
      "<strong>“A CDN is only for big companies.”</strong> Many hosts include one for free."],
 quiz=[Q("What connects your domain to your hosting server?",["A firewall","A DNS record","A JSON file","A Docker image"],1,"DNS records (e.g. an A record) point the domain to the server."),
       Q("What is the main purpose of a CDN?",["Store passwords","Serve cached copies close to users","Compile code","Assign domains"],1,"CDNs reduce latency by serving from nearby edge servers.")]),
 de=dict(title="Hosting & Domains",term="Hosting",aliases=["Hosting","Webhosting","Hosting-Anbieter","Hoster","Domain","Domains","Domainname","Domainnamen","CDN","CDNs","Content Delivery Network"],
 short="Deine Website oder App auf einem Server betreiben, der aus dem Internet erreichbar ist.",
 simple="<p>Um eine Website online zu bringen, brauchst du drei Dinge: eine <strong>Domain</strong> (den Namen, gemietet bei einem Registrar), <strong>DNS</strong> (den Wegweiser vom Namen zum Server) und <strong>Hosting</strong> (einen Rechner, der deine Dateien speichert und rund um die Uhr Anfragen beantwortet). Ein CDN kann Kopien nah an deine Besucher bringen.</p>",
 internals="""<p><strong>Hosting-Arten:</strong> statisches Hosting (nur Dateien, z. B. GitHub Pages), Shared Hosting (viele Seiten auf einem Server), ein VPS (eigener virtueller Server), verwaltete Plattformen, die deinen Code ausführen, und Serverless-Funktionen.</p>
<p><strong>Der Weg einer Anfrage:</strong> Besucher → DNS-Abfrage → (CDN-Edge) → Webserver wie nginx → deine App. Der Webserver beendet HTTPS mit einem TLS-Zertifikat.</p>
<p><strong>CDN:</strong> Ein Content Delivery Network hält zwischengespeicherte Kopien auf Servern weltweit, senkt die Latenz und schützt den Ursprungsserver vor Lastspitzen.</p>""",
 example="<p>Diese Lern-App liegt auf GitHub Pages: statische Dateien, per HTTPS aus GitHubs CDN ausgeliefert, unter <code>marcel899.github.io</code>. Für eine eigene Domain braucht es nur einen DNS-Eintrag.</p>",
 mis=["<strong>„Mit einer Domain habe ich eine Website.“</strong> Eine Domain ist nur ein Name; Hosting brauchst du trotzdem.",
      "<strong>„Statische Seiten können nicht interaktiv sein.“</strong> Sie können viel JavaScript ausführen – nur keinen Servercode.",
      "<strong>„Ein CDN ist nur für große Firmen.“</strong> Viele Hoster bieten eines gratis an."],
 quiz=[Q("Was verbindet deine Domain mit deinem Server?",["Eine Firewall","Ein DNS-Eintrag","Eine JSON-Datei","Ein Docker-Image"],1,"DNS-Einträge (z. B. ein A-Record) zeigen von der Domain auf den Server."),
       Q("Wofür ist ein CDN hauptsächlich da?",["Passwörter speichern","Zwischengespeicherte Kopien nah bei Nutzern ausliefern","Code kompilieren","Domains vergeben"],1,"CDNs senken die Latenz durch nahe Edge-Server.")]))

art("linux","infrastructure",("stack",["Applications (nginx, Python, Docker)","Shell (bash)","Linux kernel: processes, files, network","Hardware"]),
 code=("bash","""pwd                      # where am I?          → /home/ada
ls -la                   # list files incl. hidden ones and permissions
cd /var/log && tail -f syslog   # follow a log file live
cat /etc/os-release      # which distribution?
ps aux | grep nginx      # running processes
sudo systemctl restart nginx    # restart a service as admin
chmod 600 ~/.ssh/id_ed25519      # owner read/write only
df -h && free -h         # disk and memory usage"""),
 related=["ssh","vps","docker","python"],
 en=dict(title="Linux Basics",term="Linux",aliases=["Linux","Ubuntu","Debian","distribution","distributions"],
 short="The open-source operating system that runs most servers, containers and the cloud.",
 simple="<p>Linux is the operating system behind almost every server on the Internet. Instead of clicking icons, administrators type commands into a shell. It sounds old-school, but it is fast, scriptable and works the same over SSH from anywhere in the world.</p>",
 internals="""<p>The <strong>kernel</strong> manages hardware, processes, memory, files and the network. Everything else – the shell, tools, servers – runs in user space on top. A <strong>distribution</strong> (Ubuntu, Debian, Fedora …) bundles the kernel with tools and a package manager (<code>apt</code>, <code>dnf</code>).</p>
<p>Key ideas: <strong>everything is a file</strong> under one tree starting at <code>/</code>; each file has <strong>permissions</strong> for owner, group and others (read/write/execute); the <code>root</code> user can do everything, so you use <code>sudo</code> for single admin commands; services are managed by <code>systemd</code>; logs live in <code>/var/log</code>.</p>""",
 example="<p>A website is down. You SSH into the server, run <code>systemctl status nginx</code>, see it crashed, read the reason in <code>/var/log/nginx/error.log</code> (a typo in the config), fix it and restart – all in two minutes from your laptop.</p>",
 mis=["<strong>“Linux is only for experts.”</strong> A dozen commands cover most daily server work.",
      "<strong>“Always work as root.”</strong> One wrong command can wipe the system – use a normal user and sudo.",
      "<strong>“Docker containers aren’t Linux.”</strong> They use the Linux kernel of the host."],
 quiz=[Q("Which command lists files with permissions?",["ls -la","cd ..","pwd","ping"],0,"ls -la shows all files with details."),
       Q("What does sudo do?",["Deletes files","Runs one command with admin rights","Starts the GUI","Encrypts the disk"],1,"sudo runs a single command as root.")]),
 de=dict(title="Linux-Grundlagen",term="Linux",aliases=["Linux","Ubuntu","Debian","Distribution","Distributionen"],
 short="Das Open-Source-Betriebssystem, auf dem die meisten Server, Container und die Cloud laufen.",
 simple="<p>Linux ist das Betriebssystem hinter fast jedem Server im Internet. Statt Symbole anzuklicken, tippen Administratoren Befehle in eine Shell. Klingt altmodisch, ist aber schnell, automatisierbar und funktioniert per SSH von überall gleich.</p>",
 internals="""<p>Der <strong>Kernel</strong> verwaltet Hardware, Prozesse, Speicher, Dateien und das Netzwerk. Alles andere – Shell, Werkzeuge, Server – läuft darüber im User Space. Eine <strong>Distribution</strong> (Ubuntu, Debian, Fedora …) bündelt Kernel, Werkzeuge und einen Paketmanager (<code>apt</code>, <code>dnf</code>).</p>
<p>Kernideen: <strong>Alles ist eine Datei</strong> in einem Baum ab <code>/</code>; jede Datei hat <strong>Rechte</strong> für Besitzer, Gruppe und andere (Lesen/Schreiben/Ausführen); der Benutzer <code>root</code> darf alles, darum nutzt man <code>sudo</code> für einzelne Admin-Befehle; Dienste verwaltet <code>systemd</code>; Logs liegen in <code>/var/log</code>.</p>""",
 example="<p>Eine Website ist down. Du verbindest dich per SSH mit dem Server, startest <code>systemctl status nginx</code>, siehst den Absturz, liest den Grund in <code>/var/log/nginx/error.log</code> (ein Tippfehler in der Konfiguration), korrigierst ihn und startest neu – in zwei Minuten vom Laptop aus.</p>",
 mis=["<strong>„Linux ist nur für Experten.“</strong> Ein Dutzend Befehle deckt die meiste Serverarbeit ab.",
      "<strong>„Immer als root arbeiten.“</strong> Ein falscher Befehl kann das System löschen – normalen Benutzer und sudo nutzen.",
      "<strong>„Docker-Container sind kein Linux.“</strong> Sie nutzen den Linux-Kernel des Hosts."],
 quiz=[Q("Welcher Befehl listet Dateien mit Rechten?",["ls -la","cd ..","pwd","ping"],0,"ls -la zeigt alle Dateien mit Details."),
       Q("Was macht sudo?",["Löscht Dateien","Führt einen Befehl mit Admin-Rechten aus","Startet die Oberfläche","Verschlüsselt die Festplatte"],1,"sudo führt einen einzelnen Befehl als root aus.")]))

art("ssh","infrastructure",("flow",["Your laptop (private key)","encrypted tunnel – port 22","Server (authorized_keys)"]),
 code=("bash","""ssh-keygen -t ed25519 -C "laptop"          # create a key pair
ssh-copy-id deploy@203.0.113.10             # put the public key on the server
ssh deploy@203.0.113.10                     # log in – no password needed

# ~/.ssh/config – short aliases
Host myvps
    HostName 203.0.113.10
    User deploy
    IdentityFile ~/.ssh/id_ed25519

scp report.pdf myvps:/home/deploy/          # copy a file over SSH
ssh -L 8080:localhost:80 myvps              # tunnel: local 8080 → server's port 80"""),
 related=["linux","vps","encryption","authentication","tcp"],
 en=dict(title="SSH (Secure Shell)",term="SSH",aliases=["SSH","secure shell","SSH key","SSH keys"],
 short="An encrypted protocol to log into and control remote computers.",
 simple="<p>SSH gives you a terminal on a computer far away, as if you were sitting in front of it – through an encrypted tunnel nobody can read. Instead of a password you usually prove who you are with a key pair.</p>",
 internals="""<ol><li>The client opens a TCP connection to port 22.</li>
<li>The server proves its identity with its host key (you confirm the fingerprint once; it’s stored in <code>known_hosts</code>).</li>
<li>Both sides run a key exchange to create session keys – everything after this is encrypted.</li>
<li>You authenticate: the server has your <strong>public key</strong> in <code>~/.ssh/authorized_keys</code> and asks you to sign a challenge with your <strong>private key</strong>, which never leaves your laptop (public-key cryptography).</li></ol>
<p>SSH can also copy files (<code>scp</code>, <code>sftp</code>) and forward ports (tunnels).</p>""",
 example="<p>You deploy an update to your VPS: <code>ssh myvps</code>, <code>git pull</code>, <code>docker compose up -d</code>. Afterwards you disable password logins in <code>/etc/ssh/sshd_config</code>, so bots guessing passwords get nowhere.</p>",
 mis=["<strong>“I can share my private key.”</strong> Never – whoever has it can log in as you. Share only the public key.",
      "<strong>“Passwords are as good as keys.”</strong> Keys are far harder to guess or phish.",
      "<strong>“Changing the port makes SSH secure.”</strong> It reduces log noise but is not real protection – keys and a firewall are."],
 quiz=[Q("Which key goes onto the server?",["Private key","Public key","Both","Neither"],1,"The public key goes into authorized_keys; the private key stays with you."),
       Q("Which port does SSH use by default?",["22","80","443","53"],0,"SSH uses TCP port 22.")]),
 de=dict(title="SSH (Secure Shell)",term="SSH",aliases=["SSH","Secure Shell","SSH-Schlüssel"],
 short="Ein verschlüsseltes Protokoll, um sich auf entfernten Rechnern anzumelden und sie zu steuern.",
 simple="<p>SSH gibt dir ein Terminal auf einem weit entfernten Rechner, als säßest du davor – durch einen verschlüsselten Tunnel, den niemand lesen kann. Statt mit Passwort weist du dich meist mit einem Schlüsselpaar aus.</p>",
 internals="""<ol><li>Der Client öffnet eine TCP-Verbindung zu Port 22.</li>
<li>Der Server weist sich mit seinem Host-Schlüssel aus (du bestätigst den Fingerabdruck einmal; er landet in <code>known_hosts</code>).</li>
<li>Beide Seiten führen einen Schlüsselaustausch durch und erzeugen Sitzungsschlüssel – alles danach ist verschlüsselt.</li>
<li>Du authentifizierst dich: Der Server hat deinen <strong>öffentlichen Schlüssel</strong> in <code>~/.ssh/authorized_keys</code> und lässt dich eine Aufgabe mit deinem <strong>privaten Schlüssel</strong> signieren, der deinen Laptop nie verlässt (Public-Key-Kryptografie).</li></ol>
<p>SSH kann auch Dateien kopieren (<code>scp</code>, <code>sftp</code>) und Ports weiterleiten (Tunnel).</p>""",
 example="<p>Du spielst ein Update auf deinen VPS: <code>ssh myvps</code>, <code>git pull</code>, <code>docker compose up -d</code>. Danach schaltest du Passwort-Logins in <code>/etc/ssh/sshd_config</code> ab – Bots, die Passwörter raten, kommen nicht weiter.</p>",
 mis=["<strong>„Meinen privaten Schlüssel kann ich teilen.“</strong> Niemals – wer ihn hat, kann sich als du anmelden. Nur den öffentlichen teilen.",
      "<strong>„Passwörter sind so gut wie Schlüssel.“</strong> Schlüssel sind viel schwerer zu erraten oder abzufischen.",
      "<strong>„Ein anderer Port macht SSH sicher.“</strong> Er reduziert Log-Rauschen, ist aber kein echter Schutz – Schlüssel und Firewall sind es."],
 quiz=[Q("Welcher Schlüssel kommt auf den Server?",["Privater Schlüssel","Öffentlicher Schlüssel","Beide","Keiner"],1,"Der öffentliche kommt in authorized_keys; der private bleibt bei dir."),
       Q("Welchen Port nutzt SSH standardmäßig?",["22","80","443","53"],0,"SSH nutzt TCP-Port 22.")]))

art("docker","infrastructure",("stack",["Container A · Container B · Container C","Docker Engine","Host OS (Linux kernel)","Hardware / VPS"]),
 code=("dockerfile","""# Dockerfile – package a small Python web app
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000"]

# Build and run:
#   docker build -t myapp .
#   docker run -d -p 8080:8000 myapp     # host port 8080 → container port 8000"""),
 related=["linux","vps","hosting","python"],
 en=dict(title="Docker & Containers",term="Docker",aliases=["Docker","Dockerfile","docker compose"],
 short="A tool that packages an app with everything it needs into a portable container.",
 simple="<p>A container is a shipping container for software: your app plus exactly the libraries and settings it needs, sealed in one box. That box runs the same on your laptop, a VPS or in the cloud – no more “but it works on my machine”.</p>",
 internals="""<p>A <strong>Dockerfile</strong> describes how to build an <strong>image</strong>: a base system, installed packages, your code, the start command. Each step is a cached layer.</p>
<p>A <strong>container</strong> is a running instance of an image. Unlike a VM it doesn’t boot its own kernel – it shares the host’s Linux kernel. Isolation comes from kernel features: <em>namespaces</em> (own process list, network, file system view) and <em>cgroups</em> (limits on CPU and RAM). That’s why containers start in milliseconds and use little memory.</p>
<p>Images are shared via registries; <code>docker compose</code> runs several containers (app + database) together.</p>""",
 example="<p>A team’s app needs Python 3.12, PostgreSQL and Redis. With a <code>compose.yaml</code> every developer runs <code>docker compose up</code> and has the identical stack in seconds – and the same images run in production on the VPS.</p>",
 mis=["<strong>“A container is a small VM.”</strong> It shares the host kernel; a VM has its own.",
      "<strong>“Data inside a container is permanent.”</strong> It disappears with the container unless you use a volume.",
      "<strong>“Containers are automatically secure.”</strong> Isolation is weaker than VMs; don’t run as root, keep images updated."],
 quiz=[Q("What does a container share with the host?",["Nothing","The kernel","The monitor","The DNS records"],1,"Containers share the host’s Linux kernel."),
       Q("What is an image?",["A running container","The blueprint a container is started from","A screenshot","A firewall rule"],1,"An image is the packaged template; a container is a running instance.")]),
 de=dict(title="Docker & Container",term="Docker",aliases=["Docker","Dockerfile","docker compose"],
 short="Ein Werkzeug, das eine App mit allem Nötigen in einen portablen Container packt.",
 simple="<p>Ein Container ist ein Schiffscontainer für Software: deine App plus genau die Bibliotheken und Einstellungen, die sie braucht, in einer versiegelten Kiste. Die Kiste läuft auf dem Laptop, einem VPS oder in der Cloud gleich – kein „bei mir funktioniert’s aber“ mehr.</p>",
 internals="""<p>Ein <strong>Dockerfile</strong> beschreibt, wie ein <strong>Image</strong> gebaut wird: Basissystem, installierte Pakete, dein Code, der Startbefehl. Jeder Schritt ist eine zwischengespeicherte Schicht.</p>
<p>Ein <strong>Container</strong> ist eine laufende Instanz eines Images. Anders als eine VM bootet er keinen eigenen Kernel – er teilt sich den Linux-Kernel des Hosts. Die Isolation kommt von Kernel-Funktionen: <em>Namespaces</em> (eigene Prozessliste, eigenes Netzwerk, eigene Dateisicht) und <em>cgroups</em> (Grenzen für CPU und RAM). Deshalb starten Container in Millisekunden und brauchen wenig Speicher.</p>
<p>Images werden über Registries geteilt; <code>docker compose</code> startet mehrere Container (App + Datenbank) zusammen.</p>""",
 example="<p>Die App eines Teams braucht Python 3.12, PostgreSQL und Redis. Mit einer <code>compose.yaml</code> startet jeder Entwickler <code>docker compose up</code> und hat in Sekunden den identischen Stack – und dieselben Images laufen produktiv auf dem VPS.</p>",
 mis=["<strong>„Ein Container ist eine kleine VM.“</strong> Er teilt den Host-Kernel; eine VM hat einen eigenen.",
      "<strong>„Daten im Container bleiben erhalten.“</strong> Sie verschwinden mit dem Container, außer du nutzt ein Volume.",
      "<strong>„Container sind automatisch sicher.“</strong> Die Isolation ist schwächer als bei VMs; nicht als root laufen lassen, Images aktuell halten."],
 quiz=[Q("Was teilt ein Container mit dem Host?",["Nichts","Den Kernel","Den Monitor","Die DNS-Einträge"],1,"Container teilen sich den Linux-Kernel des Hosts."),
       Q("Was ist ein Image?",["Ein laufender Container","Die Vorlage, aus der ein Container gestartet wird","Ein Screenshot","Eine Firewall-Regel"],1,"Ein Image ist die gepackte Vorlage; ein Container ist eine laufende Instanz.")]))
