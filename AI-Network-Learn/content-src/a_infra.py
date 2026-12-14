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
 simple="<p>Ein VPS (Virtual Private Server) ist wie eine Mietwohnung in einem großen Haus. Das Haus, also der echte Server, teilst du dir mit anderen. Deine Wohnung gehört aber nur dir. Du hast einen eigenen Schlüssel und richtest sie ein, wie du willst.</p><p>Für ein paar Euro im Monat bekommst du so dein eigenes Linux-System mit vollen Admin-Rechten.</p>",
 internals="""<p>Ein Programm namens <strong>Hypervisor</strong> (zum Beispiel KVM) teilt einen echten Server in mehrere virtuelle Maschinen auf. Jede bekommt einen festen Anteil an Prozessor, Arbeitsspeicher und Festplatte. Jede hat ihr eigenes Betriebssystem und ist von den Nachbarn abgeschottet.</p>
<p>Du bekommst eine öffentliche IP-Adresse und verbindest dich per SSH. Ab dann bist du der Administrator. Du installierst Software, richtest die Firewall ein und kümmerst dich um Updates und Backups.</p>
<p>Im Vergleich zu Containern sind virtuelle Maschinen schwerer und starten langsamer. Dafür sind sie stärker voneinander getrennt.</p>""",
 example="<p>Ein Student mietet einen VPS mit 2 Prozessorkernen und 4 GB Arbeitsspeicher. Im DNS lässt er seine Domain per A-Record auf den Server zeigen. Dort lässt er seine Web-App in Docker laufen, abgesichert mit HTTPS. Das ist ein komplettes, echtes Setup, und es kostet im Monat ungefähr so viel wie ein Kaffee.</p>",
 mis=["<strong>„Der Anbieter kümmert sich um alles.“</strong> Meistens nicht. Updates, Sicherheit und Backups sind deine Aufgabe.",
      "<strong>„Ein VPS ist ein eigener echter Server.“</strong> Du teilst dir die Hardware mit anderen Kunden.",
      "<strong>„Als root mit Passwort einloggen ist okay.“</strong> Nutz lieber SSH-Schlüssel und einen normalen Benutzer ohne Admin-Rechte."],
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
 simple="<p>Damit deine Website im Internet erreichbar ist, brauchst du drei Dinge:</p><ul><li>eine <strong>Domain</strong>: den Namen, den du bei einem Registrar mietest,</li><li><strong>DNS</strong>: den Wegweiser, der vom Namen zum Server führt,</li><li><strong>Hosting</strong>: einen Rechner, der deine Dateien speichert und rund um die Uhr Anfragen beantwortet.</li></ul><p>Optional kommt ein CDN dazu. Es legt Kopien deiner Seite auf Server in der Nähe deiner Besucher.</p>",
 internals="""<p><strong>Arten von Hosting:</strong></p>
<ul><li><strong>Statisches Hosting:</strong> Es werden nur fertige Dateien ausgeliefert, zum Beispiel bei GitHub Pages.</li>
<li><strong>Shared Hosting:</strong> Viele Websites teilen sich einen Server.</li>
<li><strong>VPS:</strong> Du bekommst einen eigenen virtuellen Server.</li>
<li><strong>Verwaltete Plattformen:</strong> Du lädst deinen Code hoch, um den Rest kümmert sich der Anbieter.</li>
<li><strong>Serverless:</strong> Einzelne Funktionen laufen nur dann, wenn sie aufgerufen werden.</li></ul>
<p><strong>Weg einer Anfrage:</strong> Ein Besucher ruft deine Domain auf. DNS liefert die Adresse. Eventuell antwortet schon ein CDN-Server in der Nähe. Sonst geht die Anfrage an einen Webserver wie nginx und von dort an deine App. Der Webserver kümmert sich auch um HTTPS und das TLS-Zertifikat.</p>
<p><strong>CDN:</strong> Ein Content Delivery Network speichert Kopien deiner Inhalte auf Servern auf der ganzen Welt. Dadurch laden Seiten schneller, und dein eigener Server bricht bei vielen Besuchern nicht zusammen.</p>""",
 example="<p>Diese Lern-App liegt auf GitHub Pages. Es sind nur statische Dateien, die GitHub über sein CDN per HTTPS ausliefert, unter <code>marcel899.github.io</code>. Für eine eigene Domain bräuchte es nur einen zusätzlichen DNS-Eintrag.</p>",
 mis=["<strong>„Wenn ich eine Domain habe, habe ich eine Website.“</strong> Die Domain ist nur der Name. Du brauchst trotzdem Hosting.",
      "<strong>„Statische Seiten können nicht interaktiv sein.“</strong> Sie können viel JavaScript im Browser ausführen. Nur Code auf dem Server geht nicht.",
      "<strong>„Ein CDN ist nur etwas für große Firmen.“</strong> Viele Hosting-Anbieter haben eines kostenlos dabei."],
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
 simple="<p>Linux ist das Betriebssystem, auf dem fast alle Server im Internet laufen. Statt mit der Maus auf Symbole zu klicken, tippen Admins Befehle in eine Shell, also in ein Textfenster.</p><p>Das wirkt altmodisch, hat aber große Vorteile. Es geht schnell, man kann alles automatisieren, und per SSH funktioniert es von überall aus genau gleich.</p>",
 internals="""<p>Das Herz von Linux ist der <strong>Kernel</strong>. Er verwaltet die Hardware, laufende Programme, den Speicher, Dateien und das Netzwerk. Alles andere, also Shell, Werkzeuge und Server-Programme, läuft darüber.</p>
<p>Eine <strong>Distribution</strong> wie Ubuntu, Debian oder Fedora bündelt den Kernel mit Werkzeugen und einem Paketmanager. Mit dem Paketmanager (<code>apt</code> oder <code>dnf</code>) installierst du Software.</p>
<p>Ein paar Grundideen solltest du kennen:</p>
<ul><li><strong>Alles ist eine Datei.</strong> Alles liegt in einem einzigen Verzeichnisbaum, der bei <code>/</code> beginnt.</li>
<li><strong>Rechte:</strong> Für jede Datei ist festgelegt, wer sie lesen, ändern oder ausführen darf.</li>
<li><strong>root</strong> ist der Admin und darf alles. Deshalb arbeitet man als normaler Benutzer und setzt nur bei Bedarf <code>sudo</code> vor einen Befehl.</li>
<li><code>systemd</code> startet und überwacht Dienste. Protokolle (Logs) findest du in <code>/var/log</code>.</li></ul>""",
 example="<p>Deine Website ist plötzlich nicht erreichbar. Du verbindest dich per SSH mit dem Server und tippst <code>systemctl status nginx</code>. Du siehst, dass der Webserver abgestürzt ist. In <code>/var/log/nginx/error.log</code> findest du den Grund: ein Tippfehler in der Konfiguration. Du korrigierst ihn und startest nginx neu. Nach zwei Minuten läuft alles wieder, und du hast dafür nur deinen Laptop gebraucht.</p>",
 mis=["<strong>„Linux ist nur was für Profis.“</strong> Mit etwa einem Dutzend Befehlen erledigst du schon den Großteil der Serverarbeit.",
      "<strong>„Ich arbeite einfach immer als root.“</strong> Ein einziger falscher Befehl kann dann das ganze System löschen. Arbeite als normaler Benutzer und nutze sudo.",
      "<strong>„Docker-Container haben nichts mit Linux zu tun.“</strong> Container nutzen den Linux-Kernel des Rechners, auf dem sie laufen."],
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
 simple="<p>Mit SSH bekommst du ein Terminal auf einem weit entfernten Rechner. Es fühlt sich an, als würdest du direkt davor sitzen. Die Verbindung läuft durch einen verschlüsselten Tunnel, den niemand mitlesen kann.</p><p>Statt mit einem Passwort meldest du dich meistens mit einem Schlüsselpaar an.</p>",
 internals="""<ol><li>Dein Rechner baut eine TCP-Verbindung zum Server auf Port 22 auf.</li>
<li>Der Server weist sich mit seinem Host-Schlüssel aus. Beim ersten Mal bestätigst du dessen Fingerabdruck. Danach steht er in der Datei <code>known_hosts</code> und wird jedes Mal automatisch geprüft.</li>
<li>Beide Seiten vereinbaren geheime Sitzungsschlüssel. Ab jetzt ist alles verschlüsselt.</li>
<li>Jetzt meldest du dich an. Auf dem Server liegt dein <strong>öffentlicher Schlüssel</strong> in <code>~/.ssh/authorized_keys</code>. Der Server stellt dir eine Aufgabe, die du nur mit deinem <strong>privaten Schlüssel</strong> lösen kannst. Der private Schlüssel verlässt dabei nie deinen Laptop.</li></ol>
<p>SSH kann noch mehr. Mit <code>scp</code> und <code>sftp</code> kopierst du Dateien. Außerdem kannst du Ports durch den Tunnel weiterleiten.</p>""",
 example="<p>Du willst ein Update auf deinen VPS spielen. Du tippst <code>ssh myvps</code>, dann <code>git pull</code> und <code>docker compose up -d</code>. Danach schaltest du in <code>/etc/ssh/sshd_config</code> die Anmeldung per Passwort ab. Bots, die im Internet ständig Passwörter durchprobieren, haben dann keine Chance mehr.</p>",
 mis=["<strong>„Meinen privaten Schlüssel kann ich weitergeben.“</strong> Niemals. Wer ihn hat, kann sich als du anmelden. Weitergeben darfst du nur den öffentlichen Schlüssel.",
      "<strong>„Ein Passwort ist genauso gut wie ein Schlüssel.“</strong> Schlüssel sind viel schwerer zu erraten oder zu stehlen.",
      "<strong>„Ein anderer Port macht SSH sicher.“</strong> Dann tauchen weniger Angriffsversuche in den Logs auf. Echten Schutz bieten aber nur Schlüssel und eine Firewall."],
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
 simple="<p>Ein Container ist wie ein Schiffscontainer für Software. Darin steckt deine App zusammen mit genau den Bibliotheken und Einstellungen, die sie braucht. Dieser Container läuft auf deinem Laptop, auf einem VPS und in der Cloud genau gleich.</p><p>Der Satz „Aber bei mir hat es funktioniert!“ fällt damit weg.</p>",
 internals="""<p>Ein <strong>Dockerfile</strong> ist eine Bauanleitung. Darin steht, welches Grundsystem genutzt wird, welche Pakete installiert werden, wo dein Code hinkommt und mit welchem Befehl die App startet. Daraus baut Docker ein <strong>Image</strong>. Jeder Schritt wird als eigene Schicht gespeichert. Ändert sich nur ein Schritt, muss Docker nur diesen neu bauen.</p>
<p>Ein <strong>Container</strong> ist ein laufendes Image. Anders als eine virtuelle Maschine startet er kein eigenes Betriebssystem. Er nutzt den Linux-Kernel des Rechners mit. Abgeschottet wird er durch zwei Funktionen des Kernels:</p>
<ul><li><em>Namespaces</em> sorgen dafür, dass der Container nur seine eigenen Prozesse, sein eigenes Netzwerk und seine eigenen Dateien sieht.</li>
<li><em>cgroups</em> begrenzen, wie viel Prozessor und Arbeitsspeicher er nutzen darf.</li></ul>
<p>Deshalb startet ein Container in Sekundenbruchteilen und braucht wenig Speicher.</p>
<p>Fertige Images teilt man über eine Registry, eine Art App-Store für Images. Mit <code>docker compose</code> startest du mehrere Container gemeinsam, zum Beispiel deine App und eine Datenbank.</p>""",
 example="<p>Die App eines Teams braucht Python 3.12, eine PostgreSQL-Datenbank und Redis. Alles ist in einer Datei namens <code>compose.yaml</code> beschrieben. Jede Entwicklerin tippt <code>docker compose up</code> und hat nach wenigen Sekunden genau dieselbe Umgebung. Später laufen dieselben Images auch auf dem echten Server.</p>",
 mis=["<strong>„Ein Container ist eine kleine virtuelle Maschine.“</strong> Ein Container nutzt den Kernel des Rechners mit. Eine virtuelle Maschine hat ihr eigenes Betriebssystem.",
      "<strong>„Daten im Container bleiben erhalten.“</strong> Sie verschwinden, wenn der Container gelöscht wird. Wichtige Daten gehören in ein Volume.",
      "<strong>„Container sind automatisch sicher.“</strong> Sie sind weniger stark abgeschottet als virtuelle Maschinen. Lass sie nicht als root laufen und halte die Images aktuell."],
 quiz=[Q("Was teilt ein Container mit dem Host?",["Nichts","Den Kernel","Den Monitor","Die DNS-Einträge"],1,"Container teilen sich den Linux-Kernel des Hosts."),
       Q("Was ist ein Image?",["Ein laufender Container","Die Vorlage, aus der ein Container gestartet wird","Ein Screenshot","Eine Firewall-Regel"],1,"Ein Image ist die gepackte Vorlage; ein Container ist eine laufende Instanz.")]))
